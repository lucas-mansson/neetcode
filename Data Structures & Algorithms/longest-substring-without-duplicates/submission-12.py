class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0 or len(s) == 1:
            return len(s)

        left = 0
        right = 0

        currChars = set()
        currMax = 0
        while right < len(s):
            while s[right] in currChars:
                currChars.remove(s[left])
                left += 1
            currChars.add(s[right])
            right += 1
            currMax = max(currMax, right - left)

        return currMax


