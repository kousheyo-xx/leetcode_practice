class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        n=len(s)
        seen=set()
        freq={}
        stack=[]
        for ch in s:
            freq[ch]=freq.get(ch,0)+1
        for i in range(n):
            freq[s[i]]-=1
            if s[i] in seen:
                continue
            while stack and s[i]<stack[-1] and freq[stack[-1]]>0:
                rem=stack.pop()
                seen.remove(rem)
            stack.append(s[i])
            seen.add(s[i])
        return ''.join(stack)

