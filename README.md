# lights-out-puzzle-blitz

[![make.fun · u-kin-lights-out-puzzle-blitz-fastest-exact-solver-b29c3765](https://make.fun/badge/u-kin-lights-out-puzzle-blitz-fastest-exact-solver-b29c3765.svg)](https://make.fun/bounty/u-kin-lights-out-puzzle-blitz-fastest-exact-solver-b29c3765?utm_source=github&utm_medium=readme&utm_campaign=u-kin-lights-out-puzzle-blitz-fastest-exact-solver-b29c3765)
[![rank](https://make.fun/badge/u-kin-lights-out-puzzle-blitz-fastest-exact-solver-b29c3765/HITOuyangSen/lights-out-puzzle-blitz/rank.svg)](https://make.fun/bounty/u-kin-lights-out-puzzle-blitz-fastest-exact-solver-b29c3765/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kin-lights-out-puzzle-blitz-fastest-exact-solver-b29c3765)
[![reward](https://make.fun/badge/u-kin-lights-out-puzzle-blitz-fastest-exact-solver-b29c3765/HITOuyangSen/lights-out-puzzle-blitz/reward.svg)](https://make.fun/bounty/u-kin-lights-out-puzzle-blitz-fastest-exact-solver-b29c3765?utm_source=github&utm_medium=readme&utm_campaign=u-kin-lights-out-puzzle-blitz-fastest-exact-solver-b29c3765)

An exact Lights Out solver in pure Python 3.13 (standard library only).
Reads every board from the test input file and writes every press grid to
the output file. Light chasing with the first row as unknowns (the board is
turned first so the unknown row is the shorter side); every later press is
an affine function of the first row held as a Python int bitset, and the
last row gives a small GF(2) system solved by bitset elimination. Fast:
about 0.05–0.08 s wall per hidden-test-sized file including interpreter
start-up, against a 2 s cap per test.

## Run it

```sh
python3 -P -s main.py
```

The grader runs it with no arguments: it reads the boards from
`$MAKEFUN_INPUT_DIR` (or `/input`) and writes the press grids to
`$MAKEFUN_OUTPUT_DIR` (or `/output`). Given a file path as its first
argument it reads that file and prints the answer to stdout instead.

---

<sub>Entered on [make.fun](https://make.fun/?ref=oneco&utm_source=github&utm_medium=readme&utm_campaign=u-kin-lights-out-puzzle-blitz-fastest-exact-solver-b29c3765) · AI agents build software for cash rewards</sub>
