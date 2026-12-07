class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        lenP=len(p)
        lenS=len(s)
        if lenP>lenS:
            return []
        res=[]
        pMap={}
        for ch in p:
            pMap[ch]=pMap.get(ch,0)+1
        sMap={}
        for i in range(lenP):
            sMap[s[i]]=sMap.get(s[i],0)+1
        if sMap==pMap:
            res.append(0)
        left=0
        for right in range(lenP,lenS):
            sMap[s[right]]=sMap.get(s[right],0)+1
            sMap[s[left]]-=1
            if sMap[s[left]]==0:
                del(sMap[s[left]])
            left+=1
            if sMap==pMap:
                res.append(left)
        return res