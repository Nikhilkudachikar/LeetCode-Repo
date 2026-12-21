class Solution:
    def numberOfLines(self, widths, s: str) :
        c=0
        x=0
        y=0
        for i in s:
            c1=widths[ord(i)-97]
            if c+c1>100:
                x+=1
                c=0
            c+=c1
            y=c
            
        return [x+1,y]
            
