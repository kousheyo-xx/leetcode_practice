class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        if sum(cost)>sum(gas):
            return -1
        n=len(gas)
        st,tank=0,0
        for i in range(n):
            if tank<0:
                st=i
                tank=0
            tank+=gas[i]-cost[i]
        return st
