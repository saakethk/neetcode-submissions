class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map_words: dict = {}
        for word in strs:
            word_key = "".join(sorted(word))
            if word_key in map_words.keys():
                map_words[word_key].append(word)
            else:
                map_words[word_key] = [word]
        print(map_words)
        return list(map_words.values())