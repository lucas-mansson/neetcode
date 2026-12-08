class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0 for _ in temperatures]

         
        stack = deque() # deque of (temp, idx)
        for i, temp in enumerate(temperatures):
            while len(stack) > 0 and temp > stack[-1][0]:
                stackTemp, stackIndex = stack.pop()
                result[stackIndex] = i - stackIndex

            stack.append((temp, i))

        return result
         
        