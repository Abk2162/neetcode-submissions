class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        alt, pac = set(), set()

        def dfs(r,c,prev, visit):
            if min(r,c) < 0 or r == rows or c == cols or heights[r][c] < prev or (r,c) in visit:
                return  

            visit.add((r,c))
            dfs(r-1,c,heights[r][c],visit)
            dfs(r+1,c,heights[r][c],visit)
            dfs(r,c-1,heights[r][c],visit)
            dfs(r,c+1,heights[r][c],visit)

        for r in range(rows):
            dfs(r,0,heights[r][0], pac)
            dfs(r, cols-1,heights[r][cols-1], alt)

        for c in range(cols):
            dfs(0, c, heights[0][c], pac)
            dfs(rows-1,c,heights[rows-1][c],alt)

        res = alt & pac
        return list(res)
        


