class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        n=len(s)
        lastOcc={}
        for i,ch in enumerate(s):
            lastOcc[ch]=i
        res=[]
        maxOcc=0
        curr=0
        for i in range(n):
            maxOcc=max(maxOcc,lastOcc[s[i]])
            curr+=1
            if i==maxOcc:
                res.append(curr)
                curr=0
        return res
