class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        visit = set()

        def finish(a):
            if a in visit:
                return False
            visit.add(a)
            if not graph[a]:
                visit.remove(a)
                return True
            for val in graph[a]:
                if not finish(val):
                    return False
            visit.remove(a)
            graph[a] = []
            return True

        for a,b in prerequisites:
            graph[a].append(b)
        
        for i in range(numCourses):
            if not finish(i):
                return False
        return True
