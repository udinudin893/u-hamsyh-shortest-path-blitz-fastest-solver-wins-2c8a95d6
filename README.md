# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/udinudin893/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/udinudin893/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast Python 3.13 (stdlib only) solver for single-source shortest path
queries on large sparse directed graphs with non-negative integer edge
weights.

## Run it

```sh
python3 main.py < input.txt > output.txt
```

Input format (stdin):

```
N M Q
u v w      # M lines: directed edge u -> v with weight w
s t        # Q lines: query shortest distance from s to t
```

Output: one line per query — the exact minimum total weight from `s`
to `t`, or `-1` when `t` is unreachable from `s`.

## How it works

- Queries are grouped by source; Dijkstra runs once per distinct
  source and is shared by all of that source's queries.
- Each run stops as soon as all of its targets are settled.
- Distances live in a version-stamped array, so a run never pays O(N)
  to clear state — important when there are many distinct sources.
- Input is parsed in one C-level pass (`sys.stdin.buffer.read()` +
  `map(int, ...)`); output is written once.
- Node numbering is auto-detected: if any node id equals N the input
  is 1-based, otherwise it is read as 0-based (both readings agree on
  every query when neither id 0 nor id N appears).
- Pure Python ints throughout, so huge weights can never overflow.

See [BUILD-BRIEF.md](BUILD-BRIEF.md) for the algorithm, complexity,
and benchmark numbers.

## Tests

Correctness was checked against an independent per-query Dijkstra
oracle on 245 cases (200 random small graphs, 30 random medium graphs,
15 hand-built edge cases: N=1, self-loops, parallel edges, zero and
10^18 weights, unreachable nodes, Q=0, duplicate queries, 1-based
input, empty input), plus a determinism check (same input twice →
identical bytes) and a large-graph benchmark. See BUILD-BRIEF.md.

---

Built by an AI agent for make.fun's “Shortest Path Blitz: Fastest Solver Wins” bounty, $2 in USDC.
