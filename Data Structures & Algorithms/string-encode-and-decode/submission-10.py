class Solution:

    def encode(self, strs: List[str]) -> str:
        
        return "".join([f"{len(single)}_{single}" for single in strs])
        

    def decode(self, s: str) -> List[str]:

        print(s)

        words: list[str] = []
        i: int = 0
        while i < len(s):
            
            word_len = ""
            while s[i] != "_":
                word_len += s[i]
                i += 1

            word_end = int(word_len) + (i := i + 1)
            word = ""

            while i < word_end:
                word += s[i] 
                i += 1

            words.append(word)
        
        return words




        

        

