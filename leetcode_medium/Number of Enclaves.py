'''
lc=1020

You are given an m x n binary matrix grid, where 0 represents a sea cell and 1 represents a land cell.

A move consists of walking from one land cell to another adjacent (4-directionally) land cell or walking 
off the boundary of the grid.

Return the number of land cells in grid for which we cannot walk off the boundary of the grid in any  
of moves.

approch : simple idea is treaver all the border whenever i get land and at that land explore all the 
         four directional and make it as visited and after that i traalvers  the grid again whenever 
         we get grid[r][c]==1 and not visited then that is the land we can't possible to reach while 
         traversing from border

'''
from collections import deque
class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        q=deque()
        m=len(grid)
        n=len(grid[0])

        vis=[[0]*n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if i==0 or j==0 or i==m-1 or j==n-1:
                    if grid[i][j]==1:
                        vis[i][j]=1
                        q.append((i,j))
        while q:
            r,c=q.popleft()
            dire=[(0,1),(0,-1),(1,0),(-1,0)]
            for dr,dc in dire:
                nr=r+dr
                nc=c+dc
                if 0<=nr<m and 0<=nc<n and vis[nr][nc]==0 and grid[nr][nc]==1:
                    vis[nr][nc]=1
                    q.append((nr,nc))

        count=0
        for k in range(m):
            for l in range(n):
                if grid[k][l]==1 and vis[k][l]==0:
                    count+=1
        return count