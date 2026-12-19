class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0

        for u in range(len(grid)):
            for v in range(len(grid[0])):
                if grid[u][v] == "1":
                    islands += 1
                    self.dfs(grid, u, v)
        
        return islands
                
    def dfs(self, grid, u, v):
        if u < 0 or u >= len(grid) or v < 0 or v >= len(grid[0]):
            return

        if grid[u][v] != "1":
            return

        grid[u][v] = "visited"
        self.dfs(grid, u, v - 1)
        self.dfs(grid, u, v + 1)
        self.dfs(grid, u - 1, v)
        self.dfs(grid, u + 1, v)
        



