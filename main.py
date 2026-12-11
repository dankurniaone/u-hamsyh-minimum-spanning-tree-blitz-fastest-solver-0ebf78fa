"""Minimum spanning tree solver: exact Kruskal, tuned for CPU time.

Reads one graph from the only file in MAKEFUN_INPUT_DIR (default /input),
writes the MST total weight (or -1 when disconnected) to the matching
<id>.out in MAKEFUN_OUTPUT_DIR (default /output).

Input: n m, then m lines "u v w" (0-based, 0 <= w < 2**62).
Output: one line, the exact integer total, or -1.

Speed notes: one C-level parse (split + map), edges built with C-level
slicing/zip, Timsort on (weight, u, v) tuples, union-find with path
halving inlined in the hot loop, early exit once n-1 edges are taken.
"""

import os

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    names = os.listdir(INPUT_DIR)
    in_name = names[0]
    in_path = os.path.join(INPUT_DIR, in_name)
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    out_path = os.path.join(OUTPUT_DIR, out_name)

    with open(in_path, "rb") as f:
        data = f.read()

    a = list(map(int, data.split()))
    n = a[0]
    m = a[1]

    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        # edges as (weight, u, v); slicing + zip run at C speed.
        edges = list(zip(a[4::3], a[2::3], a[3::3]))
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        par = parent
        sz = size
        for w, u, v in edges:
            # find u with path halving
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            ru = u
            # find v with path halving
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            rv = v
            if ru != rv:
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    with open(out_path, "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
