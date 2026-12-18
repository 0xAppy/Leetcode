class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:

        #Edge Case
        if endWord not in wordList:
            return 0
        
        wordSet = set(wordList)

        queue = deque()

        lvl = 1
        queue.append((beginWord, lvl))

        while len(queue) != 0:
            curr_word, lvl = queue.popleft()
            if curr_word == endWord:
                return lvl
            for i in range(len(curr_word)):
                for c in "abcdefghijklmnopqrstuvwxyz":
                    if c==curr_word[i]: # avoid same word
                        continue
                    new = curr_word[:i] + c + curr_word[i+1:]
                    if new in wordSet:
                        queue.append((new, lvl+1))
                        wordSet.remove(new)
                        
        return 0

#Optimal (BFS + HashSet)

#If endWord is absent from wordList → return 0
#Start BFS from beginWord with level 1
#Change one character at a time → generate possible words
#Word exists in wordSet? → enqueue it with lvl + 1
#Remove word immediately → avoid revisiting it
#First time endWord is reached → shortest transformation sequence

#TC → O(N × L × 26 × L)  (Python string creation + hashing)
#SC → O(N × L)  (wordSet + queue)
        
        