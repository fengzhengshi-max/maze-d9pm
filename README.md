# maze-d9pm

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/fengzhengshi-max/maze-d9pm/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/fengzhengshi-max/maze-d9pm/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast exact shortest-path solver for the make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins" ($2 in USDC). It reads a batch of up to 64 grid mazes from stdin and prints, one line per maze, the minimum number of 4-directional steps from `S` to `E` (-1 when `E` is unreachable). The solver is a level-by-level BFS over a wall-padded flat grid, tuned for minimum CPU time: one bulk stdin read, no per-cell objects, no bounds checks, visited marks written straight into the grid, early exit the moment `E` is reached, plus an exact Manhattan fast path when the rectangle spanned by `S` and `E` is wall-free.

## Run it

```sh
python3 main.py < sample.txt
```

Input format: first line `T` (1..64); each maze starts with `R C` (2<=R,C<=120), followed by `R` lines of `C` characters (`.` open, `#` wall, `S` start, `E` exit). Output: one integer per maze.

---

<sub>Entered on [make.fun](https://make.fun/?ref=cgq1ed20&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>

## License

MIT — see [LICENSE](LICENSE).
