class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        def getPermutation(idx):
            if idx == len(nums) - 1:
                ans.append(nums.copy())
                return

            for i in range(idx, len(nums)):
                nums[idx], nums[i] = nums[i], nums[idx]
                getPermutation(idx+1)
                nums[idx], nums[i] = nums[i], nums[idx]

        ans = []
        getPermutation(0)
        return ans
