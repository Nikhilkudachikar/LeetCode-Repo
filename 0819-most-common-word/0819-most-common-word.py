class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        dic={}
        for i in "!?',;.":
            paragraph=paragraph.replace(i," ")
        par=paragraph.lower().split()
        max=0
        for i in par:
            dic[i]=dic.get(i,0)+1
        for i in set(banned):
            if i in dic:
                dic.pop(i)
        for k,v in dic.items():
            if max<v:
                max=v
        return next((k for k,v in dic.items() if max==v),None)
        
