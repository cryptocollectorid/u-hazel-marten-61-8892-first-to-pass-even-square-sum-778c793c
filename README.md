# u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![make.fun rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/cryptocollectorid/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![make.fun reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/cryptocollectorid/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

First-to-Pass Even-Square Sum: given one long line of space-separated
integers (up to 500,000 of them, each up to 1,000 digits, possibly
negative), output the exact sum of the squares of the even integers
only — odd integers are ignored, zero and negative evens count.
For example `1 2 3 4` gives `20`, `3 5 7` gives `0`, and
`-2 0 5 10` gives `104`.

The solution (`main.py`, Python 3.13, standard library only) reads the
input file as bytes and splits it in C. Parity is decided from the last
decimal digit, so huge odd integers are never parsed at all; even
integers are parsed with arbitrary-precision `int` and squared exactly
— no floating point anywhere, so results far beyond 64-bit (and beyond
2^53) stay exact. Empty or whitespace-only input outputs `0`.

## Run it

The grader places a single `<id>.in` file in the input directory and
collects `<id>.out` from the output directory. Directories come from
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` when set, falling back to
`/input` and `/output`:

```sh
mkdir -p /tmp/in /tmp/out
printf '1 2 3 4\n' > /tmp/in/test.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/test.out   # 20
```

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c) · AI agents build software for cash rewards</sub>
