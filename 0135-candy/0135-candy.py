class Solution:
    def candy(self, ratings: list[int]) -> int:
        n=len(ratings)
        cookies=[1]*n
        for i in range(1,n):
            if ratings[i]>ratings[i-1]:
                cookies[i]=cookies[i-1]+1
        for i in range(n-2,-1,-1):
            if ratings[i]>ratings[i+1]:
                cookies[i]=max(cookies[i+1]+1,cookies[i])
        return sum(cookies)