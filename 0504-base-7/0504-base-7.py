class Solution:
    def convertToBase7(self, num: int) -> str:
        rem=[]
        if num== 0:
            return "0"
        if num>=0:
            while num !=0:
                rem1=num%7
                rem.insert(0,str(rem1))
                num=num//7
            return "".join(rem)
        else:
            num=abs(num)    
            while num !=0:
                rem1=num%7
                rem.insert(0,str(rem1))
                num=num//7
            
            return "-"+"".join(rem)
