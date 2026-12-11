class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        n=len(points)
        points.sort(key=lambda x:x[1])
        lastEnd=points[0][1]
        arrow=1
        for i in range(1,n):
            if points[i][0]>lastEnd:
                lastEnd=points[i][1]
                arrow+=1
        return arrow
