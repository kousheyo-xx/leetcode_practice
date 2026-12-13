class Solution:
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
        n=len(costs)
        totalCost=sum(costs[i][0] for i in range(n))
        differences=[0]*n
        for i in range(n):
            differences[i]=costs[i][1]-costs[i][0]
        differences.sort()
        totalCost+=sum(differences[i] for i in range(n//2))
        return totalCost
