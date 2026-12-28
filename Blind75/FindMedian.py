class MedianFinder:

    def __init__(self):
        self.arr = []

    def addNum(self, num: int) -> None:
        self.arr.append(num)

    def findMedian(self) -> float:
        length = len(self.arr)
        self.arr.sort()
        if length % 2 == 1:
            return self.arr[length // 2]
        return (self.arr[length // 2 - 1] + self.arr[length // 2]) / 2


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()

#notes: Easy with this solution, but there is a hash map solution I am looking into.
#mastery of concepts: 9/10 if this was the solution, 5/10 for two heap solutions. It's not too hard to understand, but I need to practice more with heaps and hash maps.

import bisect
class MedianFinder:

    def __init__(self):
        self.arr = []

    def addNum(self, num: int) -> None:
        #self.arr.append(num)
        bisect.insort(self.arr, num)

    def findMedian(self) -> float:
        length = len(self.arr)
        #self.arr.sort()
        if length % 2 == 1:
            return self.arr[length // 2]
        return (self.arr[length // 2 - 1] + self.arr[length // 2]) / 2


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()

#notes: ok this is what I had originally but without bisect and it ran out of time, but sorting in addNum is faster since it keeps the array mostly sorted. Heaps are still better.
#mastery of concepts: 9/10 for this solution.

import heapq


class MedianFinder:

  def __init__(self):
    self.small = []  # max-heap (stored as negative values)
    self.large = []  # min-heap

  def addNum(self, num: int) -> None:
    # 1. Push to max-heap, then move its largest element to min-heap
    heapq.heappush(self.small, -num)
    heapq.heappush(self.large, -heapq.heappop(self.small))

    # 2. Rebalance so `small` always has >= elements than `large`
    if len(self.large) > len(self.small):
      heapq.heappush(self.small, -heapq.heappop(self.large))

  def findMedian(self) -> float:
    if len(self.small) > len(self.large):
      return -self.small[0]
    return (-self.small[0] + self.large[0]) / 2

#notes: heap solution. I need to be able to recognize when I should use a heap or heaps, which is when I need to access a min or max value repeatedly, but it's not always obvious like in this case, when two heaps are needed for a median value.
#mastery of concepts: 5/10, needs more practice.