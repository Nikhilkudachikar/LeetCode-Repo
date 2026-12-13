class Solution:
    def checkRecord(self, s: str) -> bool:
        a=0
        c=0
        for i in s:
            if i=="L":
                if s[c:c+3]=="LLL":
                    return False
                
            if i=="A":
                a+=1
                if a==2:
                    return False
            c+=1
        return True