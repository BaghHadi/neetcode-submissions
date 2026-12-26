class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        area = 0
        def dfs(i,j):
            if i>= ROWS or j >= COLS or i< 0 or j <0 or (i,j) in visited or  grid[i][j] == 0:
                return 0
            visited.add((i,j))
            return 1 + dfs(i+1,j) + dfs(i-1,j) + dfs(i,j+1)+ dfs(i,j-1)

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                area = max(area,dfs(i,j))

        return area