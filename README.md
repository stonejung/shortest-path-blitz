# shortest-path-blitz

A fast, exact single-source shortest path solver — an entry for make.fun's
["Shortest Path Blitz: Fastest Solver Wins"](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
bounty ($2 in USDC).

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/stonejung/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/stonejung/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

## How it works

One self-contained `main.py` (Python 3.13, standard library only). It reads
one case from `/input/<id>.in` and writes one answer per query to
`/output/<id>.out`:

1. **Fast parse** — the whole file is read as bytes and split into ints.
2. **Parallel edges deduplicated at load**, keeping the lightest, so
   relaxation never repeats work.
3. **Dijkstra (heapq) once per distinct source**, with early stop as soon
   as every target asked from that source is settled.
4. **Queries grouped by source**, repeated `(s, t)` pairs share one lookup,
   and `s == t` answers `0` without any search.
5. **Exact integers throughout** — no floats anywhere, so answers past
   2^53 (up to ~10^16) stay exact.

Everything is counted in nodes and edges, never wall-clock time, and every
order is fixed, so two runs on the same input produce byte-identical output.

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Input format: first line `N M Q`, then `M` lines `u v w` (directed edge
`u -> v` of weight `w`), then `Q` lines `s t` (a query). Output: one line
per query, the least total weight from `s` to `t`, or `-1` if unreachable.

## Local checks

All 4 public examples pass (ex1-brief, ex2-edges, ex3-single, p1-practice);
the practice test runs in ~0.12 s locally (cap 1.6 s). Verified against a
brute-force oracle on 3,000 random small graphs plus 18 targeted edge cases
(parallel edges, self-loops, zero weights and zero cycles, unreachable
nodes, `s == t`, chains with weights past 2^53, repeated queries), and
stress-tested at hidden-test scale: sparse 15k-node, 20k-node huge-weight
chain, 25-pair repeated queries, 291-source small graphs, hub fan-out,
0/1/2 ties, 12k-node road grid, no-edges, and a 25k-node / 60k-edge /
50k-query max-bounds case — all inside their caps.

## License

MIT — see [LICENSE](LICENSE).
