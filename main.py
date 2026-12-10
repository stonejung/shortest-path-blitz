#!/usr/bin/env python3
"""Shortest Path Blitz: fastest exact solver.

Reads one case from /input/<id>.in (or $MAKEFUN_INPUT_DIR) and writes the
answers to /output/<id>.out (or $MAKEFUN_OUTPUT_DIR).

Method: Dijkstra (heapq, exact Python ints) once per distinct source, with
early stop as soon as every target asked from that source is settled.
Queries are grouped by source, repeated (s, t) pairs share one lookup, and
parallel edges are deduplicated at load, keeping the lightest. No floats
anywhere, so answers past 2**53 stay exact. Deterministic: no wall-clock
cutoffs, no randomness.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62  # larger than any possible path: N * 1e12 <= 2.5e16


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        raise FileNotFoundError("no .in file in %s" % in_dir)

    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Adjacency with parallel edges deduplicated (keep lightest).
    adj = [dict() for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        d = adj[u]
        old = d.get(v)
        if old is None or w < old:
            d[v] = w
    adj = [list(d.items()) for d in adj]

    # Group queries by source; within a source, by target (repeated pairs
    # share one lookup). s == t answers 0 without any search.
    answers = [None] * q
    by_source = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s == t:
            answers[qi] = 0
            continue
        per_src = by_source.get(s)
        if per_src is None:
            by_source[s] = {t: [qi]}
        else:
            lst = per_src.get(t)
            if lst is None:
                per_src[t] = [qi]
            else:
                lst.append(qi)

    heappop_l = heappop
    heappush_l = heappush
    adj_l = adj
    for s, targets in by_source.items():
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        is_tgt = bytearray(n)
        for t in targets:
            is_tgt[t] = 1
        remaining = len(targets)
        while heap:
            du, u = heappop_l(heap)
            if du != dist[u]:
                continue
            if is_tgt[u]:
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj_l[u]:
                nd = du + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush_l(heap, (nd, v))
        for t, qlist in targets.items():
            d = dist[t]
            a = -1 if d == INF else d
            for qi in qlist:
                answers[qi] = a

    out_name = in_name[:-3] + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(str(a) for a in answers))
        f.write("\n")


if __name__ == "__main__":
    main()
