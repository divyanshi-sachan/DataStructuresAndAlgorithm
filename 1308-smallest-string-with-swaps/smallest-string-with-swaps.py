class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(x, y):
            px = find(x)
            py = find(y)
            if px == py:
                return
            if rank[px] < rank[py]:
                parent[px] = py
            elif rank[px] > rank[py]:
                parent[py] = px
            else:
                parent[py] = px
                rank[px] += 1
        for a, b in pairs:
            union(a, b)
        from collections import defaultdict
        groups = defaultdict(list)
        for i in range(n):
            root = find(i)
            groups[root].append(i)
        result = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for idx, char in zip(sorted(indices), chars):
                result[idx] = char
        return ''.join(result)
