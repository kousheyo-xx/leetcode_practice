class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        n=len(s)
        lastOcc={}
        for i,ch in enumerate(s):
            lastOcc[ch]=i
        res=[]
        curr=0
        maxOcc=0
        for i in range(n):
            curr+=1
            maxOcc=max(maxOcc,lastOcc[s[i]])
            if i==maxOcc:
                res.append(curr)
                curr=0
        return res
