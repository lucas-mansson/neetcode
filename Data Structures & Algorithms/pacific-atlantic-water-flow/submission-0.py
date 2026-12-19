class Solution:
    # pacific = top, left
    # atlantic = bottom, right
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # idea: Do bfs from edges and see which squares we can reach.
        directions = [[0,1], [0,-1], [1,0], [-1,0]]
        def dfs(i, j, results):
            if i < 0 or i >= len(heights) or j < 0 or j >= len(heights[0]) or (i, j) in results:
                return

            results.add((i, j))

            for r, c in directions:
                new_r = i + r
                new_c = j + c
                if new_c < 0 or new_c >= len(heights[0]) or new_r < 0 or new_r >= len(heights):
                    continue
                if heights[new_r][new_c] >= heights[i][j]:
                    dfs(new_r, new_c, results)
            return 
        
        pacific = set()
        atlantic = set()
        for i in range(len(heights[0])):
            dfs(0, i, pacific) # top
        
        for i in range(len(heights)):
            dfs(i, 0, pacific) # left

        for i in range(len(heights[0])):
            dfs(len(heights)-1, i, atlantic) # bottom
        
        for i in range(len(heights)):
            print(i)
            dfs(i, len(heights[0])-1, atlantic) #right 

        
        print(pacific)
        print(atlantic)
        
        res = []
        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if (i, j) in pacific and (i, j) in atlantic:
                    res.append([i, j])
        return res



        
        