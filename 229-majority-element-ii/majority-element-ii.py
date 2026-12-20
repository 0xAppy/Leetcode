class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:

        candidate1 = None 
        candidate2 = None 

        count1 = 0
        count2 = 0

        for num in nums:

            if num == candidate1:
                count1 +=1
                
            elif num == candidate2:
                count2 +=1

            elif count1 == 0:
                candidate1 = num
                count1 += 1

            elif count2 == 0:
                candidate2 = num
                count2 += 1

            else:
                count1 -= 1
                count2 -= 1
        
        n = len(nums)
        result = []

        freq1 = nums.count(candidate1)
        freq2 = nums.count(candidate2)

        if freq2 != 0:
            if freq2 > n//3:
                result.append(candidate2)
        if freq1 != 0:
            if freq1 > n//3:
                result.append(candidate1)

        return result

#Optimal (Boyer-Moore Voting Algorithm)

#Maintain 2 candidates → at most 2 elements can occur > n//3 times
#Matching candidate? → increase its count
#Empty candidate slot? → assign the current number
#Neither matches and both counts are non-zero? → decrease both counts
#Second pass → count actual frequencies of both candidates
#Add candidates whose frequency is greater than n//3

#TC → O(n)
#SC → O(1)  (excluding output)