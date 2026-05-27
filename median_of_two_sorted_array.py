from typing import List
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        merged=nums1+nums2
        merged.sort()

        median=len(merged)//2
        if len(merged)%2!=0:
             return merged[median]
        else:
             return (merged[median-1]+ merged[median])/2