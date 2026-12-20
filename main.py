#!/usr/bin/env python3
"""Sum of squares of the even integers on one long input line.

Reads the single ``<id>.in`` file from the input directory
(``MAKEFUN_INPUT_DIR`` or ``/input``) and writes the exact sum,
as one decimal number plus a newline, to ``<id>.out`` in the
output directory (``MAKEFUN_OUTPUT_DIR`` or ``/output``).

Exactness: parity is decided from the last decimal digit, so odd
integers (however large) are never parsed; even integers are parsed
with Python's arbitrary-precision ``int`` and squared exactly.
No floating point is used anywhere.

Repeated tokens are memoised (token -> square, or 0 for odd tokens)
in a bounded cache: inputs built from a small set of values repeated
hundreds of thousands of times then cost one dict lookup per token
instead of a fresh parse-and-square, while the bound keeps memory
flat on inputs where every token is distinct.
"""

import os
import sys


def solve(data: bytes) -> int:
    # int() / str() digit limits (default 4300) are above anything this
    # task can produce (<=1000-digit inputs, <=~2006-digit result), but
    # lift them anyway so a boundary case can never raise.
    try:
        sys.set_int_max_str_digits(1_000_000)
    except (AttributeError, ValueError):
        pass

    total = 0
    # Bounded memo: token -> square (0 for odd tokens). 8192 entries
    # comfortably covers repeat-heavy inputs (few distinct values,
    # many occurrences) while capping memory when tokens are all
    # distinct; past the cap we simply stop adding new entries and
    # fall back to computing each square directly.
    cache: dict[bytes, int] = {}
    cache_get = cache.get
    # bytes.split() with no separator splits on runs of ASCII whitespace
    # and drops empties, so empty / whitespace-only input yields no
    # tokens and the answer 0. It is implemented in C and handles a
    # 5 MB line with 500,000 tokens easily.
    for token in data.split():
        square = cache_get(token)
        if square is None:
            # Last byte is the last decimal digit; ASCII '0' is 48
            # (even), so the digit is even iff the byte is even. This
            # also covers negative numbers ('-2' ends in '2') and zero.
            if token[-1] & 1:
                square = 0
            else:
                n = int(token)
                square = n * n
            if len(cache) < 8192:
                cache[token] = square
        # Skip the big-int addition entirely for odd tokens / zeros.
        if square:
            total += square
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(os.listdir(input_dir))
    inputs = [name for name in names if name.endswith(".in")]
    if not inputs:
        # Fall back to any regular file present.
        inputs = [
            name
            for name in names
            if os.path.isfile(os.path.join(input_dir, name))
        ]

    os.makedirs(output_dir, exist_ok=True)
    for name in inputs:
        with open(os.path.join(input_dir, name), "rb") as fh:
            data = fh.read()
        result = solve(data)
        stem = name[:-3] if name.endswith(".in") else name
        out_path = os.path.join(output_dir, stem + ".out")
        with open(out_path, "wb") as fh:
            fh.write(str(result).encode("ascii"))
            fh.write(b"\n")


if __name__ == "__main__":
    main()
