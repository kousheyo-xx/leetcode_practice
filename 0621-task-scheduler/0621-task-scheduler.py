class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        length=len(tasks)
        freq={}
        for task in tasks:
            freq[task]=freq.get(task,0)+1
        maxFreq=max(freq.values())
        maxElm=0
        for task in freq:
            if freq[task]==maxFreq:
                maxElm+=1
        return max(length,((maxFreq-1)*(n+1))+maxElm)