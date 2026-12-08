"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda i: i.start)

        for i in range(len(intervals)-1):
            currMeeting = intervals[i]
            nextMeeting = intervals[i + 1]

            if currMeeting.end > nextMeeting.start:
                return False
        return True
