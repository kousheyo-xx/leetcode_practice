class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        n=len(intervals)
        intervals.sort()
        merged=[intervals[0]]
        for i in range(1,n):
            if intervals[i][0]<=merged[-1][1]:
                merged[-1][1]=max(merged[-1][1],intervals[i][1])
            else:
                merged.append(intervals[i])
        return merged