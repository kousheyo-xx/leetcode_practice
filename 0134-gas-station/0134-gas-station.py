class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        if sum(cost)>sum(gas):
            return -1
        n=len(gas)
        start=0
        tank=gas[0]-cost[0]
        for i in range(1,n):
            if tank<=0:
                start=i
                tank=0
            tank+=gas[i]-cost[i]
        return start