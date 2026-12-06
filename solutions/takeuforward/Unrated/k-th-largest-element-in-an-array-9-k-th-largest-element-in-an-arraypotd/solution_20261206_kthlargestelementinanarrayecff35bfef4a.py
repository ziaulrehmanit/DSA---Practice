class Solution:
    def kthLargestElement(self, nums, k):
        nums.sort()
        return nums[-k]
