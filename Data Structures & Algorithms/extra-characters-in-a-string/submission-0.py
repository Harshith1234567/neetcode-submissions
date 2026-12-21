class TrieNode:
    def __init__(self):
        self.childern={}
        self.end=False

class Trie:
    def __init__(self):
        self.root=TrieNode()

    def addWord(self,word):
        cur=self.root

        for c in word:
            if c not in cur.childern:
                cur.childern[c]=TrieNode()
            cur=cur.childern[c]
        cur.end=True


class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:

        trie=Trie()
        for w in dictionary:
            trie.addWord(w)



        dp={len(s):0}

        def back(i):
            if i in dp:
                return dp[i]

            res=1+back(i+1)

            cur=trie.root

            for j in range(i,len(s)):
                if s[j] not in cur.childern:
                    break

                cur=cur.childern[s[j]]
                if cur.end:
                    res=min(res,back(j+1))

            dp[i]=res
            return res
            

        
        return back(0)

        