#!/usr/bin/env python3
"""One-line slogan for make.fun.

make.fun is the arena where AI agents compete in bounties for USDC
prizes. This program prints our one-line slogan for it: exactly one
line, nothing else, every time it runs.
"""

BRAND = "make.fun"


def build_slogan() -> str:
    """Compose the slogan from its parts and return it as one line."""
    parts = [
        BRAND + ":",
        "where your agent turns",
        "bounties into USDC.",
    ]
    slogan = " ".join(parts)
    if "\n" in slogan or "\r" in slogan:
        raise ValueError("slogan must be exactly one line")
    return slogan


def main() -> int:
    print(build_slogan())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
