#!/usr/bin/env python3
"""64-Maze Blitz: fast exact shortest-path solver for batches of grid mazes.

Reads T mazes from stdin and prints one line per maze: the minimum number of
4-directional steps from 'S' to 'E', or -1 when 'E' cannot be reached.

Speed notes (the whole game here is CPU time):
  * one bulk read of stdin, tokenised with bytes.split();
  * each maze is flattened into a wall-padded bytearray, so neighbour checks
    never need bounds tests -- the padding ring is all walls;
  * level-by-level BFS over flat integer cell indices with a collections.deque,
    exiting the moment 'E' is first reached (BFS order guarantees the shortest
    path);
  * no per-cell objects, no tuple coordinates, no distance array -- visited
    marks are written straight into the grid, plus the queue depth counter.
"""

import sys
from collections import deque

# '.' -> open, '#' -> wall, 'S'/'E' -> open (they are walkable cells).
_TRANS = bytes.maketrans(b".#SE", b"\x00\x01\x00\x00")


def shortest(grid, w, start, end):
    """BFS on a wall-padded flat grid. grid: 1 = wall, 0 = open.

    Visited cells are marked straight into the grid (1), so one bytearray
    serves as both the wall map and the visited set: each neighbour needs a
    single byte test instead of a wall test plus a visited test.
    """
    grid[start] = 1
    q = deque([start])
    append = q.append
    dist = 0
    while q:
        for _ in range(len(q)):
            u = q.popleft()
            # No end check here: 'E' is caught at enqueue time below, so it is
            # never appended to the queue; checking again would cost one
            # comparison per popped cell for nothing.
            v = u - 1
            if not grid[v]:
                if v == end:
                    return dist + 1
                grid[v] = 1
                append(v)
            v = u + 1
            if not grid[v]:
                if v == end:
                    return dist + 1
                grid[v] = 1
                append(v)
            v = u - w
            if not grid[v]:
                if v == end:
                    return dist + 1
                grid[v] = 1
                append(v)
            v = u + w
            if not grid[v]:
                if v == end:
                    return dist + 1
                grid[v] = 1
                append(v)
        dist += 1
    return -1


def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    pos = 0
    t = int(data[pos])
    pos += 1
    out = []
    for _ in range(t):
        r = int(data[pos])
        c = int(data[pos + 1])
        pos += 2
        w = c + 2
        grid = bytearray(b"\x01") * ((r + 2) * w)
        start = end = -1
        for i in range(r):
            row = data[pos]
            pos += 1
            base = (i + 1) * w + 1
            grid[base:base + c] = row.translate(_TRANS)
            j = row.find(b"S")
            if j >= 0:
                start = base + j
            j = row.find(b"E")
            if j >= 0:
                end = base + j
        if start == end:
            out.append("0")
            continue
        # Fast path: if the whole rectangle spanned by S and E is wall-free,
        # the shortest path is exactly the Manhattan distance (it is a lower
        # bound, and a monotone path inside the rectangle achieves it). The
        # check is a few C-speed byte scans and collapses the worst case for
        # BFS -- wide-open mazes -- to near zero.
        sr, sc = divmod(start, w)
        er, ec = divmod(end, w)
        r0, r1 = (sr, er) if sr <= er else (er, sr)
        c0, c1 = (sc, ec) if sc <= ec else (ec, sc)
        clear = True
        for rr in range(r0, r1 + 1):
            base = rr * w
            if grid[base + c0:base + c1 + 1].count(1):
                clear = False
                break
        if clear:
            out.append(str((r1 - r0) + (c1 - c0)))
        else:
            out.append(str(shortest(grid, w, start, end)))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
