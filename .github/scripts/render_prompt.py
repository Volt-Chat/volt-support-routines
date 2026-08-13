#!/usr/bin/env python3
"""Replace {{NAME}} prompt placeholders with same-named environment values."""

import os
import re
import sys


PLACEHOLDER = re.compile(r"\{\{([A-Z][A-Z0-9_]*)\}\}")


def main() -> int:
    source = sys.stdin.read()
    missing: set[str] = set()

    def replace(match: re.Match[str]) -> str:
        name = match.group(1)
        value = os.environ.get(name)
        if not value:
            missing.add(name)
            return match.group(0)
        return value

    rendered = PLACEHOLDER.sub(replace, source)
    if missing:
        print(
            "Missing required configuration: " + ", ".join(sorted(missing)),
            file=sys.stderr,
        )
        return 2

    sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
