import sys
from operator import mul

LETTER_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)


def main():
    s = sys.stdin.buffer.read().strip()
    if not s:
        return
    out = sys.stdout.buffer.write

    # Fast path: every count is a single digit, so each pair is exactly
    # two bytes. Key a prebuilt expansion table by the pair itself
    # (little-endian uint16) and let map/join run the whole loop in C.
    if len(s) % 2 == 0 and s[::2].isalpha() and s[1::2].isdigit():
        if len(s) > 4000:
            from array import array

            table = {
                c | ((48 + d) << 8): bytes([c]) * d
                for c in range(97, 123)
                for d in range(10)
            }
            pairs = array("H")
            pairs.frombytes(s)
            out(b"".join(map(table.__getitem__, pairs)))
        else:
            letters = [bytes([i]) for i in range(256)]
            tbl = bytearray(range(256))
            for i in range(10):
                tbl[48 + i] = i
            out(
                b"".join(
                    map(
                        mul,
                        map(letters.__getitem__, s[::2]),
                        s[1::2].translate(bytes(tbl)),
                    )
                )
            )
        return

    # General path: translate letters to spaces so split() yields every
    # count at once; translate digits away to yield every letter.
    counts = s.translate(LETTER_SPACE).split()
    letters = s.translate(None, b"0123456789")

    # Large inputs with counts up to 99: reuse prebuilt expansions,
    # keyed by (letter, count-bytes) so no int() runs in the hot loop.
    if len(s) > 20000 and max(map(len, counts)) <= 2:
        try:
            cache = {
                (c, str(n).encode()): bytes([c]) * n
                for c in range(97, 123)
                for n in range(100)
            }
            out(b"".join(map(cache.__getitem__, zip(letters, counts))))
            return
        except KeyError:
            pass  # e.g. leading-zero counts: fall through to mul path

    table = [bytes([i]) for i in range(256)]
    out(b"".join(map(mul, map(table.__getitem__, letters), map(int, counts))))


if __name__ == "__main__":
    main()
