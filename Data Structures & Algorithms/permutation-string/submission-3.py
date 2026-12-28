class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        left = 0
        right = len(s1)

        s1Freqs = {}
        for char in s1:
            if char in s1Freqs:
                s1Freqs[char] += 1
            else:
                s1Freqs[char] = 1
        
        while right < len(s2) + 1:
            windowFreqs = {}
            subStr = s2[left : right]
            print(subStr)
            for char in subStr:
                if char in windowFreqs:
                    windowFreqs[char] += 1
                else:
                    windowFreqs[char] = 1
            if s1Freqs == windowFreqs:
                return True
            
            left += 1
            right += 1

        return False



        

        