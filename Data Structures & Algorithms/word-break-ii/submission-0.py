class TrieNode():
    def __init__(self):
        self.childern={}
        self.end=False

class Trie():
    def __init__(self):
        self.root=TrieNode()

    def addWord(self, word):
        curr=self.root
        for c in word:
            if c not in curr.childern:
                curr.childern[c] = TrieNode()
            curr=curr.childern[c]
        curr.end=True


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        trie=Trie()
        for word in wordDict:
            trie.addWord(word)

        def back(i,path):
            if i==len(s):
                res.append(' '.join(path))
                return 
            node=trie.root
            word=[]

            for i in range(i,len(s)):
                char=s[i]
                if char not in node.childern:
                    break

                word.append(char)
                node=node.childern[char]

                if node.end:
                    path.append(''.join(word))
                    back(i+1,path)
                    path.pop()



        res=[]
        back(0,[])
        return res
        