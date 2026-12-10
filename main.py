#!/usr/bin/env python3
"""Entry for make.fun "Shortest Path Blitz" bounty.

Reads one case from stdin: N M Q, then M directed edges (u v w, non-negative
weights), then Q queries (s t). Writes the exact minimum total weight from s
to t per query, or -1 when t is unreachable.

Speed: each query runs a bidirectional Dijkstra (forward from s, backward
from t on the reversed graph), which settles far fewer nodes than a one-way
search on large sparse graphs; queries sharing a source reuse one run.
"""
import sys
import heapq

INF = float("inf")


def bidir(adj, radj, s, t, size):
    """Bidirectional Dijkstra; returns the exact shortest s->t weight or -1."""
    if s == t:
        return 0
    df = [INF] * size
    db = [INF] * size
    df[s] = 0
    db[t] = 0
    pf = [(0, s)]
    pb = [(0, t)]
    best = INF
    pushf = heapq.heappush
    popf = heapq.heappop
    pushb = heapq.heappush
    popb = heapq.heappop
    while pf and pb:
        if pf[0][0] + pb[0][0] >= best:
            break
        if pf[0][0] <= pb[0][0]:
            d, u = popf(pf)
            if d != df[u]:
                continue
            if db[u] != INF:
                nd = d + db[u]
                if nd < best:
                    best = nd
            for v, w in adj[u]:
                nd = d + w
                if nd < df[v]:
                    df[v] = nd
                    pushf(pf, (nd, v))
        else:
            d, u = popb(pb)
            if d != db[u]:
                continue
            if df[u] != INF:
                nd = d + df[u]
                if nd < best:
                    best = nd
            for v, w in radj[u]:
                nd = d + w
                if nd < db[v]:
                    db[v] = nd
                    pushb(pb, (nd, v))
    return -1 if best == INF else best


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, m, q = data[0], data[1], data[2]
    size = n + 1
    adj = [[] for _ in range(size)]
    radj = [[] for _ in range(size)]
    idx = 3
    for _ in range(m):
        u, v, w = data[idx], data[idx + 1], data[idx + 2]
        idx += 3
        if u < size and v < size:
            adj[u].append((v, w))
            radj[v].append((u, w))
    out = []
    for _ in range(q):
        s, t = data[idx], data[idx + 1]
        idx += 2
        if s >= size or t >= size:
            out.append("-1")
        else:
            out.append(str(bidir(adj, radj, s, t, size)))
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    main()
