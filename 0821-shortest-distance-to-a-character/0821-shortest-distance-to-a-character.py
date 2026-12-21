class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        ind=[]
        res=[]
        preres=[]
        for index,ch in enumerate(s):
            if ch == c:
                ind.append(index)
        for index,ch in enumerate(s):
            for i in ind:
                preres.append(abs(index-i))
            res.append(min(preres))
            preres.clear()
        return res

            
