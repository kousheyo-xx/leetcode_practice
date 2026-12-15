class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack=[]
        for d in num:
            d=int(d)
            while stack and k>0 and d<stack[-1]:
                stack.pop()
                k-=1
            stack.append(d)
        while k>0:
            if stack:
                stack.pop()
            k-=1
        res=''.join(str(d) for d in stack).lstrip('0')
        return res if res else '0'