class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        def dfs(r,c):
            if (r,c) in visited:
                return 0
            if not (0<=r<rows) or not (0<=c<cols) or grid[r][c]==0:
                return 1
            else:
                visited.add((r,c))
            return (dfs(r+1, c)+
                    dfs(r, c+1)+
                    dfs(r-1, c)+
                    dfs(r, c-1))

        rows=len(grid)
        cols=len(grid[0])
        visited=set()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    return dfs(r,c)
        
        