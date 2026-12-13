class Solution:
    def reverseWords(self, s: str) -> str:
        s=s.split()
        s1=[]
        for i in s:
            s1.append(i[::-1])
        return " ".join(s1)
        