class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        count=Counter(tasks)
        maxFreq=max(count[task] for task in count)
        maxElm=0
        for task in count:
            if count[task]==maxFreq:
                maxElm+=1
        return max(len(tasks),((maxFreq-1)*(n+1))+maxElm)
        