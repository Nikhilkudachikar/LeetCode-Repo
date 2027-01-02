class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        s1 = sentence.split()
        c1=0
        for i in s1:
            if "a" in i[0] or "e" in i[0] or "i" in i[0] or "o" in i[0] or "u" in i[0]:
                s1[c1] = i+"ma"+("a"*(c1+1))
            elif "A" in i[0] or "E" in i[0] or "I" in i[0] or "O" in i[0] or "U" in i[0]:
                s1[c1] = i+"ma"+("a"*(c1+1))
            else:
                s1[c1] = s1[c1][1::]+s1[c1][0]+"ma"+("a"*(c1+1))
            c1+=1
        return " ".join(s1)