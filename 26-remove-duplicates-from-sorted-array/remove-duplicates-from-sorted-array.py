class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        l, r = 0, 1

        while r < len(nums):
            if nums[l] == nums[r]:
                r += 1
            else:
                l += 1
                nums[l] = nums[r]
                r += 1
        return l+1

#Optimal (Two Pointers)

#l → position of the last unique element
#r → scans through the array
#Duplicate found? → move r forward
#New unique element found? → move l forward
#Place the new unique element at nums[l]
#Continue until all elements are processed
#Return l + 1 → number of unique elements

#TC → O(n)
#SC → O(1)
        
        