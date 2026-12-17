class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        l=[]
        for i in words:
            e=i.lower()
            if set(e).difference(set("qwertyuiop")):
                pass
            else:
                l.append(i)
            if set(e).difference(set("asdfghjkl")):
                pass
            else:
                l.append(i)
            if set(e).difference(set("zxcvbnm")):
                pass
            else:
                l.append(i)
        return l


        