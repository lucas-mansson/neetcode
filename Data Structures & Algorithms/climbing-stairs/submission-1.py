class Solution:
    def climbStairs(self, n: int) -> int:
        NOT_CALCULATED = -1
        cache = [NOT_CALCULATED for _ in range(n)]

        def climb(step):
            if step > n:
                return 0
            if step == n:
                return 1
            
            if cache[step] != NOT_CALCULATED:
                return cache[step]
            
            cache[step] = climb(step + 1) + climb(step + 2)
            return cache[step]
        
        return climb(0)
                


        