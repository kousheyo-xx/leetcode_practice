class Solution:
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
        n=len(costs)
        total=sum(cost[0] for cost in costs)
        diff=[cost[1]-cost[0] for cost in costs]
        diff.sort()
        total+=sum(diff[:n//2])
        return total