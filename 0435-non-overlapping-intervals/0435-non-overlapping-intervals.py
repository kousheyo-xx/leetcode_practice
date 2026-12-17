class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        n=len(intervals)
        intervals.sort(key=lambda x:x[1])
        lastPoint=intervals[0][1]
        count=0
        for i in range(1,n):
            if intervals[i][0]<lastPoint:
                count+=1
            else:
                lastPoint=intervals[i][1]
        return count