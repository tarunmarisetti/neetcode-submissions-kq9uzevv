from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # def dfs(r,c):
        #     if not(0<=r<rows) or not(0<=c<cols) or grid[r][c]=="0":
        #         return
        #     grid[r][c]="0"
        #     dfs(r+1, c)
        #     dfs(r, c+1)
        #     dfs(r-1, c)
        #     dfs(r, c-1)
        def bfs(r,c):
            q=deque([(r,c)])
            grid[r][c]='0'
            while q:
                r,c=q.popleft()
                for x, y in directions:
                    newR, newC=x+r, y+c 
                    if not(0<=newR<rows) or not(0<=newC<cols) or grid[newR][newC]=='0':
                        continue
                    q.append((newR, newC))
                    grid[newR][newC]='0'

        rows=len(grid)
        cols=len(grid[0])
        directions=[(1,0),(0,1),(-1,0),(0,-1)]
        noOfIslands=0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]=="1":
                    noOfIslands+=1
                    # dfs(r,c)
                    bfs(r,c)
        return noOfIslands

        