class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        lastOcc={}
        for i,ch in enumerate(s):
            lastOcc[ch]=i
        maxOcc=0
        curr=0
        res=[]
        for i,ch in enumerate(s):
            maxOcc=max(maxOcc,lastOcc[ch])
            curr+=1
            if i==maxOcc:
                res.append(curr)
                curr=0
        return res