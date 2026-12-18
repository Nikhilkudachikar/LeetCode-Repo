class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        code=[".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        index={ ch:code[index] for index,ch in enumerate("abcdefghijklmnopqrstuvwxyz")}
        w=[]
        for i in words:
            e=""
            for ch in i:
                e+=index[ch]
            w.append(e)
        w1=set(w)
        w1=list(w1)
        return len(w1)


