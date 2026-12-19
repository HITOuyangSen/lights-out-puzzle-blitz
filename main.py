"""Lights Out exact solver (make.fun bounty u-kin-lights-out-puzzle-blitz).

Reads every board from the test's input file and writes every press grid to
the test's output file. Input layout (RULES.txt): one or more boards back to
back; each board is a line "R C" then R lines of C characters ('1' = lit).
Boards are 3..40 a side on hidden tests (public examples include a 2x2).

Method: light chasing with the first row as unknowns. The board is turned
first so the unknown row is the shorter side. Every later press and every
last-row light is an affine function of the first row's presses, held as a
Python int (bits 0..C-1 = dependence mask, bit C = constant); the last row
gives C equations in C unknowns, solved by bitset elimination over GF(2).
Free presses are left out. Fully deterministic: no randomness, no time,
no I/O besides the two files, standard library only.

Interface: the grader runs `python3 -P -s main.py` with no arguments and
passes the directories as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR (a
container sets them to /input and /output). As a fallback, a file path
given as argv[1] is read and the answer is printed to stdout.
"""

import os
import sys


def _solve_system(equations, n):
    """Solve mask.x = const over GF(2); equations are ints, bit n = const.

    Returns the solution int x (free variables set to 0), or None if the
    system is inconsistent.
    """
    pivots = {}
    mask_all = (1 << n) - 1
    for e in equations:
        v = e
        while True:
            m = v & mask_all
            if not m:
                if (v >> n) & 1:
                    return None  # 0 = 1: inconsistent
                break  # 0 = 0: no information
            h = m.bit_length() - 1
            p = pivots.get(h)
            if p is None:
                pivots[h] = v
                break
            v ^= p
    # Back-substitute from the lowest pivot bit up: each pivot row's mask
    # holds only bits at or below its own highest bit.
    x = 0
    for h in sorted(pivots):
        row = pivots[h]
        const = (row >> n) & 1
        mask = row & ((1 << h) - 1)
        bit = const ^ bin(mask & x).count("1") & 1
        if bit:
            x |= 1 << h
    return x


def solve_board(rows, r_count, c_count):
    """Return the press grid (list of strings) turning the board all dark."""
    # Turn the board so the unknown row is the shorter side.
    transposed = False
    if c_count > r_count:
        rows = ["".join(rows[r][c] for r in range(r_count))
                for c in range(c_count)]
        r_count, c_count = c_count, r_count
        transposed = True
    r, c = r_count, c_count
    const_bit = 1 << c

    # Board rows as ints, bit j = cell (row, j) lit.
    lit = []
    for row in rows:
        v = 0
        for j, ch in enumerate(row):
            if ch == "1":
                v |= 1 << j
        lit.append(v)

    # Affine press rows: entry = mask over first-row presses (bits 0..c-1)
    # plus constant (bit c). First row presses are the unknowns themselves.
    prev2 = [0] * c  # row above the current row (all zero for row 0)
    prev1 = [1 << j for j in range(c)]  # row 0 presses = x_j
    # Chase the lights down: row r+1 is forced by row r.
    press_rows = [prev1]
    for i in range(r - 1):
        nxt = [0] * c
        brow = lit[i]
        prow = prev1
        pprow = prev2
        for j in range(c):
            v = prow[j] ^ pprow[j]
            if (brow >> j) & 1:
                v ^= const_bit
            if j:
                v ^= prow[j - 1]
            if j + 1 < c:
                v ^= prow[j + 1]
            nxt[j] = v
        press_rows.append(nxt)
        prev2, prev1 = prev1, nxt

    # Last-row equations: every cell of the last row must end dark.
    last = press_rows[-1]
    above = press_rows[-2] if r > 1 else [0] * c
    equations = []
    brow = lit[-1]
    for j in range(c):
        v = last[j] ^ above[j]
        if j:
            v ^= last[j - 1]
        if j + 1 < c:
            v ^= last[j + 1]
        if (brow >> j) & 1:
            v ^= const_bit
        equations.append(v)

    x = _solve_system(equations, c)
    if x is None:
        raise ValueError("board has no solution")

    # Evaluate every press row at x.
    out = []
    for prow in press_rows:
        v = 0
        for j, a in enumerate(prow):
            bit = ((a >> c) & 1) ^ (bin(a & x).count("1") & 1)
            if bit:
                v |= 1 << j
        out.append(v)

    lines = []
    for v in out:
        lines.append("".join("1" if (v >> j) & 1 else "0"
                             for j in range(c)))
    if transposed:
        lines = ["".join(lines[i][j] for i in range(r))
                 for j in range(c)]
    return lines


def parse_boards(data):
    """Parse back-to-back boards from the input file's text."""
    tokens = data.split()
    boards = []
    i = 0
    n = len(tokens)
    while i < n:
        r = int(tokens[i])
        c = int(tokens[i + 1])
        i += 2
        rows = tokens[i:i + r]
        if len(rows) != r:
            raise ValueError("truncated board")
        i += r
        boards.append((rows, r, c))
    return boards


def main(argv):
    if len(argv) > 1:
        with open(argv[1], "r", encoding="ascii") as f:
            data = f.read()
        boards = parse_boards(data)
        out_lines = []
        for rows, r, c in boards:
            out_lines.extend(solve_board(rows, r, c))
        sys.stdout.write("\n".join(out_lines) + "\n")
        return 0

    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(os.listdir(in_dir))
    if not names:
        raise ValueError("no input file in " + in_dir)
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "r", encoding="ascii") as f:
        data = f.read()
    boards = parse_boards(data)
    out_lines = []
    for rows, r, c in boards:
        out_lines.extend(solve_board(rows, r, c))
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(names[0])[0]
    out_path = os.path.join(out_dir, stem + ".out")
    with open(out_path, "w", encoding="ascii", newline="\n") as f:
        f.write("\n".join(out_lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
