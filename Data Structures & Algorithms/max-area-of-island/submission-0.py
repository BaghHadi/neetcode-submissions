class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        res = 0
        def iles(i,j):
            if i>= len(grid) or j >= len(grid[0]) or i< 0 or j <0:
                return 0
            if (i,j) in visited : 
                return 0
            if grid[i][j] == 0 :
                return 0
            visited.add((i,j))
            return 1 + iles(i+1,j) + iles(i-1,j) + iles(i,j+1)+ iles(i,j-1)

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                nbiles = iles(i,j)
                res = max(res,nbiles)

        return res