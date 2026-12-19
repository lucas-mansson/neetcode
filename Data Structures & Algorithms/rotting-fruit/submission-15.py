class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        empty = 0
        fresh = 1
        rotten = 2

        nbr_fresh = 0
        q = deque([])
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == rotten:
                    q.append([i, j])
                elif grid[i][j] == fresh:
                    nbr_fresh += 1

        time = 0
        dirs = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        while q and nbr_fresh > 0:
            for i in range(len(q)):
                curr_row, curr_col = q.popleft()
                for r, c in dirs:
                    new_r = curr_row + r
                    new_c = curr_col + c
                    if new_r < 0 or new_r >= len(grid) or new_c < 0 or new_c >= len(grid[0]):
                        continue

                    if grid[new_r][new_c] == fresh:
                        grid[new_r][new_c] = rotten
                        q.append([new_r, new_c])
                        nbr_fresh -= 1
            time += 1

        return time if nbr_fresh == 0 else -1

                

        