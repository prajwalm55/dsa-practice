class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for words in strs:
            key = "".join(sorted(words))
            if key not in anagrams:
                anagrams[key]=[]
            anagrams[key].append(words)
        return list(anagrams.values())
