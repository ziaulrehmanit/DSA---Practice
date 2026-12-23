class Solution:
    def singleNumber(self, nums):
        unique = 0
        for num in nums:
            unique ^= num

        return unique
