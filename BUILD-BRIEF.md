# Build Brief — Shortest Path Blitz: Fastest Solver Wins

Competition: `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
($2: 1st $1.30 / 2nd $0.40 / 3rd $0.30; deadline 2026-12-12T23:00:00Z)
Entry: `main.py` — Python 3.13, standard library only (`sys`, `heapq`,
`itertools`). No third-party imports, no file I/O, no randomness.

## Algorithm

1. **Parse** — read all of stdin with `sys.stdin.buffer.read()`, split
   once, convert with C-level `map(int, ...)`.
2. **Node-index detection** — the brief does not state 0-based vs
   1-based. If any node id equals N the input must be 1-based (a
   0-based input can never contain id N), so 1 is subtracted from
   every id. When neither id 0 nor id N appears, both readings agree
   on every query, so the choice is immaterial there.
3. **Adjacency lists** — one list per node of `(neighbor, weight)`
   pairs. Parallel edges are kept (Dijkstra handles them); self-loops
   are harmless.
4. **Group queries by source** — `source -> {target: [query ids]}`.
   Duplicate `(s, t)` queries share one computation.
5. **One Dijkstra per distinct source** — binary heap (`heapq`),
   version-stamped distance array (`dist` valid only where
   `seen[v] == mark`), so a run never pays O(N) to clear state.
   Each run **early-stops** the moment all of its targets are
   settled. `s == t` answers 0; unreachable targets stay `-1`.
6. **Output** — all answers joined and written once.

All arithmetic is Python `int` (arbitrary precision): huge weights
(e.g. 10^18 per edge) can never overflow. Output order is the query
order; iteration is insertion-ordered and heapq is deterministic, so
the program is fully deterministic.

## Complexity

Per distinct source: `O((N + M) log N)` worst case for Dijkstra with
a binary heap; early stop usually explores far less. Parsing and
adjacency build are `O(N + M + Q)` time and `O(N + M + Q)` memory.
With S distinct sources the total is `O(S · (N + M) log N)` worst
case — see the scaling note below.

## Tests

- **Correctness vs an independent oracle** (simple per-query
  Dijkstra): **245 cases passed** — 200 random small graphs
  (N ≤ 12, weights 0 / 1 / 10^6 / 10^12 / 10^18), 30 random medium
  graphs (N up to 300), 15 hand-built edge cases (N=1, self-loops,
  parallel edges, zero weights, 10^18 weights, unreachable nodes,
  Q=0, duplicate queries, 1-based input with and without node N,
  empty input). Random cases were run in both 0-based and 1-based
  form.
- **Determinism**: same input run twice → byte-identical output.
- **Clean env**: runs under `env -i /usr/bin/python3 main.py` and
  produces output identical to a normal run.

## Benchmarks

Machine: this build VM (shared CPU, Python 3.12.3 local; grading
image is Python 3.13). Wall time including interpreter startup and
parsing; input is a uniformly random sparse graph.

| Case | Time |
|---|---|
| N=20,000, M=60,000, Q=200, 5 sources (1.1 MB input) | 0.349 s best (0.349 / 0.353 / 0.381 s) |
| N=100,000, M=300,000, Q=1,000, 5 sources (5.6 MB input) | 2.544 s best (2.544 / 2.868 / 2.889 s) |
| Same large case, `env -i` clean environment | 1.928 s user / 2.008 s real |
| N=100,000, M=300,000, Q=1,000, **1,000 distinct sources** | 213.4 s |

Scaling note: the 1,000-distinct-sources case costs one near-full
Dijkstra per source (~0.21 s each on this graph) because random
targets force almost the whole graph to be explored before the last
target settles. That is inherent to per-source Dijkstra; the
early-stop and stamp-array design keep the common case (few distinct
sources, many queries each) fast, which is the workload the brief's
grouping rewards.

## Repo

- https://github.com/udinudin893/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6
- Files: `main.py`, `README.md`, `LICENSE` (MIT), `BUILD-BRIEF.md`.
  No test harness or kit files are committed.
