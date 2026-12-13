class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        list3=list1.copy()
        l1=set(list1)
        l2=set(list2)
        l4=l1&l2
        l4=list(l4)
        c=[]
        l5=[]
        for i in l4:
            l1=list1.index(i)
            l2=list2.index(i)
            c.append(l1+l2)
        M=min(c)
        for i in range(len(l4)):
            if c[i]==M:
                l5.append(l4[i])
        return l5


