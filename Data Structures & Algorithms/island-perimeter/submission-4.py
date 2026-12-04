from collections import deque
class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        q=deque()
        visited=set()
        directions=[(0,1),(1,0),(-1,0),(0,-1)]

        def bfs(r,c):
            q.append((r,c))
            visited.add((r,c))
            perimeter=0
            while q:
                r,c=q.popleft()
                for x,y in directions:
                    newX,newY=x+r,y+c
                    if not(0<=newX<rows) or not(0<=newY<cols) or grid[newX][newY]==0:
                        perimeter+=1
                    elif (newX, newY) not in visited:
                        q.append((newX, newY))
                        visited.add((newX, newY))
            return perimeter

        rows=len(grid)
        cols=len(grid[0])
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    return bfs(r,c)
        
        return 0

       


        