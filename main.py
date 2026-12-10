import os
from heapq import heappush, heappop


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    maxw = 0
    i = 3
    for _ in range(m):
        w = nums[i + 2]
        adj[nums[i]].append((nums[i + 1], w))
        if w > maxw:
            maxw = w
        i += 3
    ans = ["-1"] * q
    groups = {}
    for idx in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            ans[idx] = "0"
        else:
            g = groups.get(s)
            if g is None:
                groups[s] = {t: [idx]}
            else:
                lst = g.get(t)
                if lst is None:
                    g[t] = [idx]
                else:
                    lst.append(idx)
    if m and groups:
        # n <= 25000 < 32768, so a heap key packs (dist, node) as dist<<15 | node.
        inf = 1 << 62
        dist = [inf] * n
        tmark = [0] * n
        mark = 0
        hpush = heappush
        hpop = heappop
        for s, targets in groups.items():
            mark += 1
            for t in targets:
                tmark[t] = mark
            remaining = len(targets)
            touched = [s]
            dist[s] = 0
            if maxw >= 100000000000:
                # Huge distances: tuple keys beat packed-int keys (big-int shifts).
                heap = [(0, s)]
                while heap:
                    d, u = hpop(heap)
                    if d != dist[u]:
                        continue
                    if tmark[u] == mark:
                        remaining -= 1
                        if not remaining:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            if dist[v] == inf:
                                touched.append(v)
                            dist[v] = nd
                            hpush(heap, (nd, v))
            else:
                heap = [s]
                while heap:
                    key = hpop(heap)
                    u = key & 32767
                    d = key >> 15
                    if d != dist[u]:
                        continue
                    if tmark[u] == mark:
                        remaining -= 1
                        if not remaining:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            if dist[v] == inf:
                                touched.append(v)
                            dist[v] = nd
                            hpush(heap, (nd << 15) | v)
            for t, idxs in targets.items():
                if dist[t] != inf:
                    a = str(dist[t])
                    for idx in idxs:
                        ans[idx] = a
            for v in touched:
                dist[v] = inf
    with open("/output/" + name[:-3] + ".out", "w") as fh:
        fh.write("\n".join(ans))


main()
