"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # 2 pointer, O(n log n)
        
        startTimes = sorted([i.start for i in intervals])
        endTimes = sorted([i.end for i in intervals])

        start = 0
        end = 0
        maxNbrRooms = 0
        currNbrRooms = 0
        while start < len(intervals):
            if startTimes[start] < endTimes[end]:
                start += 1
                currNbrRooms += 1
            else:
                end += 1
                currNbrRooms -= 1
            maxNbrRooms = max(maxNbrRooms, currNbrRooms)
        return maxNbrRooms





        