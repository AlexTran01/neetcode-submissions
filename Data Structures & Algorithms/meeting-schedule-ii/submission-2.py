"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

# count = 0 1 2 3 4
# timeARoomWouldBeFree = ?, minheap
#   -------------------------------
#                   ------                         # starting > ending time of earlier:
#    ------
#             -----
#                   ------
#
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key= lambda x: x.start)
        minHeap = [] # the most current that we will have our free room
        rooms = 0

        for inter in intervals:
            start, end = inter.start, inter.end
            if not minHeap:
                rooms += 1
                heapq.heappush(minHeap, end)
                continue

            if start < minHeap[0]:
                rooms += 1
            else:
                heapq.heappop(minHeap)

            heapq.heappush(minHeap, end)

        return rooms

                
