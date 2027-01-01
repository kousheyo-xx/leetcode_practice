class Solution:
    def smallestSubsequence(self, s: str) -> str:
        n=len(s)
        stack=[]
        freq=Counter(s)
        seen=set()
        for i in range(n):
            freq[s[i]]-=1
            if s[i] in seen:
                continue
            while stack and s[i]<stack[-1] and freq[stack[-1]]>0:
                seen.remove(stack.pop())
            seen.add(s[i])
            stack.append(s[i])
        return ''.join(stack)
