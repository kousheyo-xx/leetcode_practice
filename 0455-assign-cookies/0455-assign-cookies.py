class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        gLen,sLen=len(g),len(s)
        i,j=0,0
        cookie=0
        while i<gLen and j<sLen:
            if s[j]>=g[i]:
                i+=1
                j+=1
                cookie+=1
            elif s[j]<g[i]:
                j+=1
        return cookie