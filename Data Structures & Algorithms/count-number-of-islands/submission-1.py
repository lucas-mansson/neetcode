class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        nbrIslands = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1":
                    self.dfs(grid, row, col)
                    nbrIslands += 1
        return nbrIslands

    def dfs(self, grid, row, col):
        if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]):
            return

        if grid[row][col] != "1":
            return

        grid[row][col] = "visited"
        self.dfs(grid, row-1, col) 
        self.dfs(grid, row, col-1)
        self.dfs(grid, row+1, col)
        self.dfs(grid, row, col+1)
