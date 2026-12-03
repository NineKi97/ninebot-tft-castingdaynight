#!/usr/bin/env python3
"""Build the plaintext Ninebot 5" TFT day/night theme frame.

This only builds the 11-byte plaintext frame. It does NOT perform BLE
connection, Ninebot V2 authentication or frame encryption; feed the result
into your own authenticated session layer.
"""

from __future__ import annotations

import argparse

BOARD_TFT = 0x23
CMD_THEME = 0x06
REG_THEME = 0xF7


def build_frame(night: bool) -> bytes:
    """Return the plaintext `0x23:0x06 index=0xF7` frame."""
    payload = bytes((0x01, 0x00, 0x01 if night else 0x00, 0x00))
    return bytes((0x5A, 0xA5, len(payload), 0x3E, BOARD_TFT, CMD_THEME, REG_THEME)) + payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the Ninebot TFT day/night theme frame")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--night", action="store_true", help="night theme (light text)")
    group.add_argument("--day", action="store_true", help="day theme (dark text)")
    args = parser.parse_args()

    night = bool(args.night)
    frame = build_frame(night)
    print(" ".join(f"{b:02X}" for b in frame))

    # The output must stay stable; these are the verified on-vehicle bytes.
    assert build_frame(True) == bytes.fromhex("5AA5043E2306F701000100")
    assert build_frame(False) == bytes.fromhex("5AA5043E2306F701000000")


if __name__ == "__main__":
    main()
