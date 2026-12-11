# maze-blitz-64

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ezreal23/maze-blitz-64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Ezreal23/maze-blitz-64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fast exact maze solver for [64-Maze Blitz](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142):
reads each batch from `/input/<id>.in`, writes one shortest-path length
(or -1) per maze to `/output/<id>.out`.

Each maze becomes one big-int bitmask with a zero padding column on both
sides, so a whole BFS level expands with four shifts and two ANDs —
bit-parallel BFS whose cost is distance × mask words instead of per-cell
Python work. Rows are parsed with a bytes translation table straight into
binary integers.

Verified: public sample (8, -1); 300 random mazes against a deque BFS
reference, all matching. Local timings at the 250,000-cell test cap:
17 open 120×120 mazes in ~21 ms, a 120×120 snake maze (distance 7258)
in ~28 ms, 64 random 62×62 mazes in ~14 ms — far inside the 0.75 s cap.
Python 3 standard library only; no network.
