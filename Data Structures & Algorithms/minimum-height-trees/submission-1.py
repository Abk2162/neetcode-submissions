class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n <= 2:
            return list(range(n))

        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        degree = [len(adj[i]) for i in range(n)]
        q = deque([i for i in range(n) if degree[i] == 1])

        remaining = n
        while remaining > 2:
            remaining -= len(q)
            for _ in range(len(q)):
                node = q.popleft()
                for neighbor in adj[node]:
                    degree[neighbor] -= 1
                    if degree[neighbor] == 1:
                        q.append(neighbor)

        return list(q)