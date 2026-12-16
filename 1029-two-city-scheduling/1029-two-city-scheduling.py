class Solution:
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
        n=len(costs)
        diff=[0]*n
        for i in range(n):
            diff[i]=costs[i][1]-costs[i][0]
        diff.sort()
        total=sum(cost[0] for cost in costs)
        return total+sum(diff[:n//2])