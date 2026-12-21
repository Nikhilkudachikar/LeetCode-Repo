class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        ind=[]
        res=[1 for _ in range(len(s))]
        preres=[]
        for index,ch in enumerate(s):
            if ch == c:
                ind.append(index)
        res1=0
        for index,ch in enumerate(s):
            for i in ind:
                preres.append(abs(index-i))
            res[res1]=min(preres)
            res1+=1
            preres.clear()
        return res

            
