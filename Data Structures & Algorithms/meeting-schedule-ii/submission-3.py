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
        intervals.sort(key= lambda x: x.start) # nlogn
        minHeap = [] # the most current that we will have our free room
        # rooms = 0

        for inter in intervals: # n
            start, end = inter.start, inter.end
               
            if minHeap and start >= minHeap[0]:
                heapq.heappop(minHeap)
  
            heapq.heappush(minHeap, end)#logn

        return len(minHeap)

                
