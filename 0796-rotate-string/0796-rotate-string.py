class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        s=list(s)
        goal=list(goal)
        for i in range(len(s)):
            if s==goal:
                return True
            else:
                s1=s.pop(0)
                s.append(s1)
        return False
                