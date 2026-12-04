class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        edgeMap = defaultdict(list)
        count = 0
        visit = set()
        for a,b in edges:
            edgeMap[a].append(b)
            edgeMap[b].append(a)

        def dfs(cur, prev):
            if cur in visit:
                return False
            visit.add(cur)
            for val in edgeMap[cur]:
                if val == prev:
                    continue 
                dfs(val, cur)
            return True
        
        for i in range(n):
            if dfs(i,-1):
                count += 1
        return count
        

        
