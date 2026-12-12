# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/prisma-ui/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/prisma-ui/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An entry for the make.fun [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty.

`main.py` (Python 3.13, stdlib only) reads the graph from `/input/<id>.in` and writes the exact MST weight (or -1) to `/output/<id>.out`. Edges are bucketed by the digit length of their weight token: with no leading zeros, byte order inside one length is numeric order, so buckets in ascending length, each sorted, are Kruskal order — and only edges actually scanned need their tokens parsed to integers. Union-find with path halving and union by size does the rest, stopping the moment the tree is complete.

