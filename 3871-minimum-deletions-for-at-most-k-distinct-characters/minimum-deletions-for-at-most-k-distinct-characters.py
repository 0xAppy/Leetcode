class Solution:
    def minDeletion(self, s: str, k: int) -> int:

        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        count = []

        for key,val in freq.items():
            count.append(val)

        count.sort()

        d = len(count) - k

        if d <= 0:
            return 0
        else:
            return sum(count[:d])
            
#Optimal (HashMap + Greedy)

#Count the frequency of each distinct character
#Store all character frequencies in a list
#Sort frequencies in ascending order
#Need to remove len(freq) - k distinct characters
#Delete characters with the smallest frequencies first
#Sum those frequencies → minimum deletions required

#TC → O(n + d log d)
#SC → O(d)