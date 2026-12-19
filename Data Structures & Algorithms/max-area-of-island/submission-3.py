class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        max_area = 0 

        for u in range(len(grid)):
            for v in range(len(grid[0])):
                if grid[u][v] == 1:
                    area = self.dfs(grid, u, v, 0)
                    max_area = max(area, max_area)
        
        return max_area

    def dfs(self, grid, u, v, curr_area):
        if u < 0 or v < 0 or u >= len(grid) or v >= len(grid[0]):
            return curr_area
        if grid[u][v] != 1:
            return curr_area

        grid[u][v] = -1
        new_area = curr_area + 1 

        a = self.dfs(grid, u+1, v, new_area)
        b = self.dfs(grid, u-1, v, a)
        c = self.dfs(grid, u, v+1, b)
        d = self.dfs(grid, u, v-1, c)
        return d




        

        