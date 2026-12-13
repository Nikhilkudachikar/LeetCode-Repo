class Solution:
    def reverseWords(self, s: str) -> str:
        s=s.split()
        s1=""
        for i in s:
            s1= s1+i[::-1]+" "
        return s1.strip()
        