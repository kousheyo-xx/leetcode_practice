class Solution:
    def reconstructQueue(self, people: list[list[int]]) -> list[list[int]]:
        def sortPeople(people):
            n=len(people)
            for i in range(n-1):
                swap=False
                for j in range(n-i-1):
                    if people[j+1][0]>people[j][0]:
                        people[j],people[j+1]=people[j+1],people[j]
                        swap=True
                    elif people[j+1][0]==people[j][0]:
                        if people[j+1][1]<people[j][1]:
                            people[j],people[j+1]=people[j+1],people[j]
                            swap=True
                if not swap:
                    break
            return people
        people=sortPeople(people)
        res=[]
        for p in people:
            res.insert(p[1],p)
        return res