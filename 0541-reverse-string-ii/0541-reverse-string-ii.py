class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        c=0
        str1=""
        o=0
        e=0
        num =len(s)//k
        if num == 0:
            str1+= s[::-1]
            return str1
        for i in range(1,num+1):
            if i%2!=0:
                str1+= s[c:c+k][::-1]
                o+=1
            else:
                str1+= s[c:c+k]
                e+=1
            c=c+k
        if (o+e)%2!=1:
            str1+=s[c::][::-1]
        else:
            str1+=s[c::]
        return str1
