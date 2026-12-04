class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        prereq = defaultdict(set)
        for a,b in prerequisites:
            if b in prereq.keys():
                prereq[b].add(a)
            else:
                prereq[b] = {a}
        visit = set()

        def dfs(a):
            if a in visit:
                return prereq[a]
            visit.add(a)
            res = set()
            for val in prereq[a]:
                res |= dfs(val)
            prereq[a] |= res
            return prereq[a]
        
        for i in range(numCourses):
            dfs(i)

        result = []
        for u,v in queries:
            result.append(u in prereq[v])
        return result
