class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        count = 0
        visit = set()

        def nearbyWord(w1, w2):
            error = 0
            for i in range(len(w1)):
                if w1[i] != w2[i]:
                    error += 1
                if error == 2:
                    return False
            return True
        
        def returnCompatibleWords(word, bag):
            res = []
            for w in bag:
                if w not in visit and nearbyWord(w, word):
                    res.append(w)
            return res
        
        q = deque()
        for all in returnCompatibleWords(beginWord, wordList):
            q.append(all) 
        while q:
            count += 1
            for val in range(len(q)):
                w = q.popleft()
                visit.add(w)
                if w == endWord:
                    return count+1
                else:
                    for possible in returnCompatibleWords(w, wordList):
                        q.append(possible)
        return 0


        