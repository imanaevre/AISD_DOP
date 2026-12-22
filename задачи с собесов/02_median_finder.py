from heapq import heappop, heappush, heappushpop


class MedianFinder:
    def __init__(self):
        self.lower = []  # Максимум в корне за счёт смены знака.
        self.upper = []

    def addNum(self, num):
        heappush(self.upper, -heappushpop(self.lower, -num))
        if len(self.upper) > len(self.lower):
            heappush(self.lower, -heappop(self.upper))

    def findMedian(self):
        if len(self.lower) > len(self.upper):
            return -self.lower[0]
        return (self.upper[0] - self.lower[0]) / 2
