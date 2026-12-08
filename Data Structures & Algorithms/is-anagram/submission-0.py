class Solution:

    def getWordCounts(self, word):
        char_counts: dict = {}
        for character in word:
            if character not in char_counts:
                char_counts[character] = 0
            char_counts[character] += 1
        return char_counts

    def isAnagram(self, s: str, t: str) -> bool:
        if (self.getWordCounts(s) == self.getWordCounts(t)):
            return True
        else:
            return False


        