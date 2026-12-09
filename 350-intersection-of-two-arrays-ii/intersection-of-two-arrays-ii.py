class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:

        nums1.sort()
        nums2.sort()

        i, j = 0, 0  

        result = []

        while i < len(nums1) and j < len(nums2):

            if nums1[i] == nums2[j]:
                result.append(nums1[i])
                i += 1
                j += 1
            elif nums1[i] < nums2[j]:
                i += 1
            else:
                j += 1

        return result

#Better (Sorting + Two Pointers)

#Sort both arrays → elements become easy to compare
#Equal elements? → add to result and move both pointers
#nums1[i] < nums2[j]? → move i forward
#Otherwise → move j forward
#Each element is processed at most once
#Duplicates are automatically handled

#TC → O(n log n + m log m)
#SC → O(min(n, m))  (output space, excluding sorting space)