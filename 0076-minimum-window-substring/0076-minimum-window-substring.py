class Solution:
    def minWindow(self, s: str, t: str) -> str:
        lenS=len(s)
        lenT=len(t)
        if lenT>lenS:
            return ""
        l,r=0,0
        ansLen=float('inf')
        tMap={}
        for ch in t:
            tMap[ch]=tMap.get(ch,0)+1
        need=len(tMap)
        sMap={}
        have=0
        left=0
        for right in range(lenS):
            sMap[s[right]]=sMap.get(s[right],0)+1
            if s[right] in tMap and tMap[s[right]]==sMap[s[right]]:
                have+=1
            while have==need:
                if right-left+1<ansLen:
                    l=left
                    r=right
                    ansLen=right-left+1
                sMap[s[left]]-=1
                if s[left] in tMap and tMap[s[left]]>sMap[s[left]]:
                    have-=1
                left+=1
        return s[l:r+1] if ansLen!=float('inf') else ""