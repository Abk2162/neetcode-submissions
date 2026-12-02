class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        cycle, visit = set(), set()
        output = []
        for a,b in prerequisites:
            graph[a].append(b)
        def dfs(a):
            if a in cycle:
                return False 
            if a in visit:
                return True

            cycle.add(a)
            for pre in graph[a]:
                if not dfs(pre):
                    return False
            cycle.remove(a)
            visit.add(a)
            output.append(a)
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return []
        
        return output