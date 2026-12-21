class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        dic={}
        for i in "!?',;.":
            paragraph=paragraph.replace(i," ")
        par=paragraph.lower().split()
        for i in banned:
            for c in range(par.count(i)):
                par.remove(i)
        max=0
        for i in par:
            dic[i]=dic.get(i,0)+1
            if max< dic[i]:
                max=dic[i]
        return next((k for k,v in dic.items() if v == max),None)
        
