class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        num3 = nums1 + nums2
        num3.sort()
        
        n = len(num3)
        mid = n//2

        if n%2 ==1:
            return num3[mid]
        else:
            return (num3[mid-1]+num3[mid])/2
        