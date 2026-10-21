"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start)
        ans = []
        for x in intervals:
            if not ans or x.start >= ans[-1][1]:
                ans.append([x.start,x.end])
            else:
                return False
        return True