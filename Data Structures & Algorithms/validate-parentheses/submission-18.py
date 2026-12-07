class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()

        leftToRight = {
            '[': ']',
            '{': '}',
            '(': ')',
        }

        for paren in s:
            if paren in leftToRight.keys():
                stack.append(paren)
                continue

            if len(stack) == 0:
                return False

            left = stack.pop()
            if leftToRight[left] != paren:
                return False

        return len(stack) == 0


        