[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dankurniaone/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dankurniaone/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz: Fastest Solver Wins

An exact MST solver in Python 3.13, standard library only.

[Bounty page](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

## How it works

Kruskal's algorithm, tuned for CPU time:

- One C-level parse: `split` + `map(int, ...)` over the whole input.
- Edges built with C-level slicing and `zip` as `(weight, u, v)` tuples.
- Timsort on the tuples, so the lightest edge always comes first.
- Union-find with path halving inlined in the hot loop, union by size.
- Early exit the moment `n - 1` edges are taken, plus two cheap shortcuts:
  `n == 1` answers `0`, and `m < n - 1` answers `-1` without sorting.

Exact integers throughout, so weights up to `2**62 - 1` and totals past
`2**63` stay exact. Loops and repeated edges are handled naturally:
a loop never joins two components, and the lightest copy of a repeated
edge wins the sort.

## Run

```sh
python3 main.py
```

It reads the only file in `/input` (or `MAKEFUN_INPUT_DIR`) and writes
the answer to the matching `<id>.out` in `/output`
(or `MAKEFUN_OUTPUT_DIR`).

Input: `n m`, then `m` lines `u v w`. Output: one line, the MST total
weight, or `-1` when the graph is not connected.
