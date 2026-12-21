class Solution:
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
        n=len(costs)
        diff=[costs[i][1]-costs[i][0] for i in range(n)]
        diff.sort()
        total=sum(cost[0] for cost in costs)
        total+=sum(diff[:n//2])
        return total