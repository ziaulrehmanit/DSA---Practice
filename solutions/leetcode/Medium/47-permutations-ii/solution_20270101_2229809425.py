class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        def getPermutation(idx):
            if idx == len(nums) - 1:
                ans.append(nums.copy())
                return

            seen = set()
            for i in range(idx, len(nums)):
                if nums[i] in seen:
                    continue
                seen.add(nums[i])

                nums[idx], nums[i] = nums[i], nums[idx]
                getPermutation(idx+1)
                nums[idx], nums[i] = nums[i], nums[idx]

        ans = []
        getPermutation(0)
        return ans
