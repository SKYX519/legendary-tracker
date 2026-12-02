class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra = self.find(a)
        rb = self.find(b)

        if ra == rb:
            return

        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra

        self.parent[rb] = ra

        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1


class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        dsu = DSU(n)

        for a, b in pairs:
            dsu.union(a, b)

        components = {}

        for i in range(n):
            root = dsu.find(i)
            components.setdefault(root, []).append(i)

        res = list(s)

        for indices in components.values():
            chars = sorted(s[idx] for idx in indices)

            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return "".join(res)