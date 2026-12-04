class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = ""
        
        # merge, word1[i] first then word2[i]
        # stop when we reach the end of the shorter word
        for i in range(min(len(word1), len(word2))):
            res += word1[i]
            res += word2[i]
        
        # append the remainder of the longer word
        if len(word1) > len(word2):
            res += word1[len(word2) : len(word1)]
        elif len(word2) > len(word1):
            res += word2[len(word1) : len(word2)]
        
        return res