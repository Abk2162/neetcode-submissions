class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def bfs(root):

            queue = deque([root])
            visited = {root}
            height = -1

            while queue:
                height += 1
                for _ in range(len(queue)):
                    node = queue.popleft()
                    for neighbor in adj[node]:
                        if neighbor not in visited:
                            visited.add(neighbor)
                            queue.append(neighbor)
            return height
        res = []
        returnVals = []
        for val in range(n):
            res.append(bfs(val))
        leastVal = min(res)
        for val in range(n):
            if res[val] == leastVal:
                returnVals.append(val)
        return returnVals