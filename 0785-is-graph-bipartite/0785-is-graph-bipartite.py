class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        n = len(graph)
        color = [-1] * n
        ans = True

        def dfs(node):
            nonlocal ans
            for nei in graph[node]:
                if color[nei] != -1 and color[nei] == color[node]:
                    ans = False
                elif color[nei] == -1:
                    color[nei] = 1 - color[node]
                    dfs(nei)


        for node in range(n):
            if color[node] == -1:
                color[node] == 0
                dfs(node)
        return ans