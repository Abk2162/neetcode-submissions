class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        count = 0
        wordSet = set(wordList)
        wordSet.discard(beginWord)
        if endWord not in wordSet:
            return 0
        
        def returnCompatibleWords(word):
            res = []
            for i in range(len(word)):
                prefix, suffix = word[:i], word[i+1:]
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    candidate = prefix + ch + suffix
                    if candidate in wordSet:
                        res.append(candidate)
                        wordSet.remove(candidate)
            return res
        
        q = deque()
        for all in returnCompatibleWords(beginWord):
            q.append(all) 
        while q:
            count += 1
            for val in range(len(q)):
                w = q.popleft()
                
                if w == endWord:
                    return count+1
                else:
                    for possible in returnCompatibleWords(w):
                        q.append(possible)
        return 0


        