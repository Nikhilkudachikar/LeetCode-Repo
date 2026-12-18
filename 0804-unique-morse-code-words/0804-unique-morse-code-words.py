class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        code=[".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        index={ ch:code[index] for index,ch in enumerate("abcdefghijklmnopqrstuvwxyz")}
        w=set()
        for i in words:
            e=""
            for ch in i:
                e+=index[ch]
            w.add(e)
        #w1=set(w)
        w1=list(w)
        return len(w1)


