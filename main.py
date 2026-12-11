#!/usr/bin/env python3
"""Fast minimum spanning tree solver.

Reads the graph from each /input/<id>.in file (first line: vertex and
edge counts, then one "u v w" line per edge, 0-based endpoints) and
writes the exact MST total weight, or -1 when disconnected, to
/output/<id>.out. Kruskal's algorithm over edges sorted by weight,
with union-find using path halving and union by size.
"""

import os
import sys


def mst_total(data: bytes) -> int:
    # Parse every integer at once; the sort dominates the runtime.
    nums = list(map(int, data.split()))
    if len(nums) < 2:
        return -1
    n, m = nums[0], nums[1]
    if n <= 1:
        return 0
    edges = [(nums[i + 2], nums[i], nums[i + 1]) for i in range(2, 2 + 3 * m, 3)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == n - 1:
            return total
    return -1


def main() -> None:
    files = []
    if os.path.isdir("/input"):
        files = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    if not files:
        sys.stdout.write(str(mst_total(sys.stdin.buffer.read())) + "\n")
        return
    os.makedirs("/output", exist_ok=True)
    for name in files:
        with open(os.path.join("/input", name), "rb") as fh:
            answer = mst_total(fh.read())
        with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
            fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
