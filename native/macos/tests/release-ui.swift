// Native, external UI input/capture for the unchanged shipped desktop.
// No product linking, injected code, private callbacks or test platform.
import AppKit
import ApplicationServices
import Foundation

let input = URL(fileURLWithPath: CommandLine.arguments[1])
let output = URL(fileURLWithPath: CommandLine.arguments[2])
let request = try JSONSerialization.jsonObject(with: Data(contentsOf: input)) as! [String: Any]
var result: [String: Any] = ["action": request["action"]!, "uid": getuid()]
func write() throws {
    try JSONSerialization.data(withJSONObject: result, options: [.prettyPrinted, .sortedKeys]).write(to: output, options: .atomic)
}
func fail(_ message: String) -> Never {
    result["error"] = message
    try? write()
    exit(1)
}
let action = request["action"] as! String
if action == "preflight" {
    result["accessibility"] = AXIsProcessTrusted()
    result["post_event"] = CGPreflightPostEventAccess()
    result["screen_capture"] = CGPreflightScreenCaptureAccess()
    try write()
    exit(0)
}
guard let pid = request["pid"] as? Int32,
      let app = NSRunningApplication(processIdentifier: pid),
      app.executableURL?.path == "/usr/local/libexec/lurker-qualification/host-finish-20261128-b1219d28fd90/Lurker.app/Contents/MacOS/lurker-desktop",
      !app.isTerminated else { fail("exact shipped target is absent") }
result["pid"] = pid
result["launch_date"] = app.launchDate?.timeIntervalSince1970
if let expected = request["launch_date"] as? Double,
   app.launchDate?.timeIntervalSince1970 != expected { fail("target launch identity changed") }
let rows = (CGWindowListCopyWindowInfo([.optionOnScreenOnly, .excludeDesktopElements], kCGNullWindowID) as? [[String: Any]] ?? [])
let own = rows.filter { ($0[kCGWindowOwnerPID as String] as? NSNumber)?.int32Value == pid && ($0[kCGWindowLayer as String] as? Int) == 0 }
guard own.count == 1 else { fail("expected exactly one owned visible window") }
result["windows"] = own
if action == "inspect" {
    try write()
    exit(0)
}
guard AXIsProcessTrusted() && CGPreflightPostEventAccess() else { fail("native Accessibility/event permission unavailable") }
app.activate(options: [.activateIgnoringOtherApps])
Thread.sleep(forTimeInterval: 0.15)
switch action {
case "click":
    let point = CGPoint(x: request["x"] as! Double, y: request["y"] as! Double)
    for type in [CGEventType.leftMouseDown, .leftMouseUp] {
        guard let event = CGEvent(mouseEventSource: nil, mouseType: type, mouseCursorPosition: point, mouseButton: .left) else { fail("mouse event unavailable") }
        event.post(tap: .cghidEventTap)
    }
case "key":
    let code = CGKeyCode(request["keycode"] as! Int)
    for down in [true, false] {
        guard let event = CGEvent(keyboardEventSource: nil, virtualKey: code, keyDown: down) else { fail("keyboard event unavailable") }
        if request["command"] as? Bool == true { event.flags = .maskCommand }
        if request["shift"] as? Bool == true { event.flags.insert(.maskShift) }
        event.postToPid(pid)
    }
case "type":
    let text = Array((request["text"] as! String).utf16)
    guard let event = CGEvent(keyboardEventSource: nil, virtualKey: 0, keyDown: true) else { fail("text event unavailable") }
    text.withUnsafeBufferPointer { event.keyboardSetUnicodeString(stringLength: text.count, unicodeString: $0.baseAddress) }
    event.postToPid(pid)
case "scroll":
    let point = CGPoint(x: request["x"] as! Double, y: request["y"] as! Double)
    CGEvent(mouseEventSource: nil, mouseType: .mouseMoved, mouseCursorPosition: point, mouseButton: .left)?.post(tap: .cghidEventTap)
    guard let event = CGEvent(scrollWheelEvent2Source: nil, units: .pixel, wheelCount: 1, wheel1: Int32(request["delta"] as! Int), wheel2: 0, wheel3: 0) else { fail("scroll event unavailable") }
    event.post(tap: .cghidEventTap)
case "capture":
    guard CGPreflightScreenCaptureAccess() else { fail("native screen capture permission unavailable") }
    let id = (own[0][kCGWindowNumber as String] as! NSNumber).stringValue
    let path = request["path"] as! String
    let process = Process()
    process.executableURL = URL(fileURLWithPath: "/usr/sbin/screencapture")
    process.arguments = ["-x", "-l", id, path]
    try process.run()
    process.waitUntilExit()
    result["capture_exit"] = process.terminationStatus
    result["path"] = path
    guard process.terminationStatus == 0 else { fail("owned window capture failed") }
default: fail("unknown UI action")
}
try write()
