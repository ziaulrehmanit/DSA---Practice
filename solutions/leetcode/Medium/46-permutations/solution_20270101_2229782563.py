class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        def getPermutation(nums, idx, ans):
            if idx == len(nums):
                ans.append(nums.copy())
                return

            for i in range(idx, len(nums)):
                nums[idx], nums[i] = nums[i], nums[idx]
                getPermutation(nums, idx+1, ans)
                nums[idx], nums[i] = nums[i], nums[idx]

        ans = []
        getPermutation(nums, 0, ans)
        return ans
