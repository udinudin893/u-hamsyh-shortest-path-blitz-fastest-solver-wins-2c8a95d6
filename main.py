"""Shortest Path Blitz: Fastest Solver Wins.

Reads one case from stdin:
    N M Q
    M lines: u v w   (directed edge u -> v, non-negative integer weight w)
    Q lines: s t     (query: shortest distance from s to t)

Writes one line per query: the exact minimum total weight, or -1 if
t is unreachable from s.

Method: group queries by source, run Dijkstra once per distinct source
with a binary heap, and stop a run as soon as every target of that
source is settled. Distances are kept in a stamp array so a run never
pays O(N) to clear state. All arithmetic is Python ints (no overflow).

Node numbering: the brief does not state 0-based vs 1-based. This
program detects it: if any node id equals N, the input must be
1-based (a 0-based input can never contain id N), so 1 is subtracted
from every id. When no id equals N and no id is 0, both readings agree
on every query, so the choice is immaterial there.
"""

import sys
from heapq import heappop, heappush
from itertools import islice


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    nums = list(map(int, data))
    if len(nums) < 3:
        return
    n, m, q = nums[0], nums[1], nums[2]
    if n <= 0:
        # No nodes: every query is unreachable.
        sys.stdout.write("".join("-1\n" for _ in range(q)))
        return
    edge_end = 3 + 3 * m

    # --- detect 1-based numbering (see module docstring) ---
    mx = 0
    if m:
        mx = max(islice(nums, 3, edge_end, 3), default=0)
        v = max(islice(nums, 4, edge_end, 3), default=0)
        if v > mx:
            mx = v
    if q:
        v = max(islice(nums, edge_end, edge_end + 2 * q), default=0)
        if v > mx:
            mx = v
    off = 1 if mx == n else 0

    # --- adjacency lists ---
    adj = [[] for _ in range(n)]
    for i in range(3, edge_end, 3):
        adj[nums[i] - off].append((nums[i + 1] - off, nums[i + 2]))

    # --- group queries by source: source -> {target: [query ids]} ---
    ans = [-1] * q
    by_src = {}
    qb = edge_end
    for qi in range(q):
        s = nums[qb + 2 * qi] - off
        t = nums[qb + 2 * qi + 1] - off
        tgt = by_src.get(s)
        if tgt is None:
            by_src[s] = {t: [qi]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [qi]
            else:
                lst.append(qi)

    # --- one Dijkstra per distinct source, stamp arrays, early stop ---
    dist = [0] * n       # valid only where seen[v] == mark
    seen = [0] * n
    mark = 0
    hpop = heappop
    hpush = heappush
    for s, tgt in by_src.items():
        mark += 1
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        pending = set(tgt)
        while heap:
            d, u = hpop(heap)
            if d != dist[u]:
                continue
            if u in pending:
                pending.discard(u)
                for qi in tgt[u]:
                    ans[qi] = d
                if not pending:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    dist[v] = nd
                    seen[v] = mark
                    hpush(heap, (nd, v))

    sys.stdout.write("\n".join(map(str, ans)))
    if q:
        sys.stdout.write("\n")


if __name__ == "__main__":
    solve()
