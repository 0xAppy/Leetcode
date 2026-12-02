class Solution:
    def findNumbers(self, nums: list[int]) -> int:

        result = 0

        for i in nums:
            if len(str(i)) % 2 == 0:
                result += 1
        
        return result

#Optimal

#Check every number in nums
#Convert number to string → count its digits
#Even number of digits? → increment result
#Return total count

#TC → O(n × d)  (d = maximum number of digits)
#SC → O(d)  (temporary string conversion)