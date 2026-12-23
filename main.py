import re
import sys

# Run-length decoder: a3b2c1 -> aaabbc (char followed by repeat count).
# Also accepts count-first form (3a2b) when the input starts with a digit.
CHAR_FIRST = re.compile(rb"([^\d])(\d+)")
COUNT_FIRST = re.compile(rb"(\d+)([^\d])")


def decode(data: bytes) -> bytes:
    if data[:1].isdigit():
        return COUNT_FIRST.sub(lambda m: m.group(2) * int(m.group(1)), data)
    # bytes multiplication in C beats any Python-level loop per run.
    return CHAR_FIRST.sub(lambda m: m.group(1) * int(m.group(2)), data)


def main() -> None:
    data = sys.stdin.buffer.read().strip()
    if b"\n" in data:  # multi-case input: decode each line on its own
        out = b"\n".join(decode(line.strip()) for line in data.split(b"\n"))
    else:  # hot path: one encoded line, one regex pass, no splitting
        out = decode(data)
    sys.stdout.buffer.write(out + b"\n" if out else b"")


if __name__ == "__main__":
    main()
