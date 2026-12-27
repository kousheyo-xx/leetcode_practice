class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        n=len(points)
        points.sort()
        lastPoint=points[0][1]
        arrow=1
        for i in range(1,n):
            if points[i][0]>lastPoint:
                arrow+=1
                lastPoint=points[i][1]
            else:
                lastPoint=min(lastPoint,points[i][1])
        return arrow