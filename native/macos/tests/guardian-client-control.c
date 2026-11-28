/* SPDX-License-Identifier: MIT
 * Isolated pilot client: component identity is independently checked by the
 * controller against the built driver. The production entry pins its own hash.
 */
#include "../guardian-client.h"
int main(int argc, char **argv) {
  return argc == 3 ? lgc_request(argv[1], argv[2], NULL) : 64;
}
