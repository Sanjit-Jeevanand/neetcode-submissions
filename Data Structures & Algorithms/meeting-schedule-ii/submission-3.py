"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
from heapq import heappush, heappop

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: x.start)
        rooms = []
        for x in intervals:
            if rooms and x.start >= rooms[0]:
                heappop(rooms)
            heappush(rooms,x.end)
        return len(rooms)