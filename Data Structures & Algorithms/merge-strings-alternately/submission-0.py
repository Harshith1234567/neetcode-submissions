class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n=min(len(word1),len(word2))

        t=''

        for i in range(n):
            t+=word1[i]
            t+=word2[i]

        t+=word1[i+1:]
        t+=word2[i+1:]

        return t