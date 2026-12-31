class Solution:
    def majorityElement(self, nums):
        n = len(nums)
        cnt = i = 0
        while i < n:
            if cnt == 0:
                num = nums[i]
                cnt = 1
            elif num == nums[i]:
                cnt += 1
            else:
                cnt -= 1
            i += 1

        return num
