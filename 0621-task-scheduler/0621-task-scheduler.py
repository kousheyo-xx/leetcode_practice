class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        freq={}
        for task in tasks:
            freq[task]=freq.get(task,0)+1
        maxFreq=max(freq[task] for task in tasks)
        maxCount=0
        for task in freq.keys():
            if freq[task]==maxFreq:
                maxCount+=1
        return max(len(tasks),((maxFreq-1)*(n+1))+maxCount)