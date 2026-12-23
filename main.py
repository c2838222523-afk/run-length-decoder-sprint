import sys
from operator import mul

LETTER_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
LETTERS = [bytes([i]) for i in range(256)]


def main():
    s = sys.stdin.buffer.read().strip()
    if not s:
        return
    counts = s.translate(LETTER_SPACE).split()
    letters = s.translate(None, b"0123456789")
    sys.stdout.buffer.write(
        b"".join(map(mul, map(LETTERS.__getitem__, letters), map(int, counts)))
    )


if __name__ == "__main__":
    main()
