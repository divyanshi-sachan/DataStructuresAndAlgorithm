from collections import defaultdict
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)
        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1
        start = pairs[0][0]
        for node in degree:
            if degree[node] == 1:
                start = node
                break
        result = []
        def dfs(node):
            while graph[node]:
                nei = graph[node].pop()
                dfs(nei)
            result.append(node)
        dfs(start)
        result.reverse()
        ans = []
        for i in range(len(result) - 1):
            ans.append([result[i], result[i + 1]])
        return ans
