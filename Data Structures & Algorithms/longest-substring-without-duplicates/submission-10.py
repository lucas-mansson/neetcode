class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0

        currentChars = set()
        subStrLength = 0
        while right < len(s):
            while s[right] in currentChars:
                currentChars.remove(s[left])
                left += 1

            currentChars.add(s[right])
            subStrLength = max(subStrLength, right - left + 1)
            right += 1

        return subStrLength
        