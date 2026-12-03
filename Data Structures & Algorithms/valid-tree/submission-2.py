class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = defaultdict(list)
        visit = set()

        for a,b in edges:
                graph[a].append(b)
                graph[b].append(a)
        
        def dfs(a,prev):
            if a in visit: 
                return False
            visit.add(a)
            for edge in graph[a]:
                if edge == prev:
                    continue
                if not dfs(edge, a):
                    return False
            return True

        return dfs(0,-1) and len(visit) == n