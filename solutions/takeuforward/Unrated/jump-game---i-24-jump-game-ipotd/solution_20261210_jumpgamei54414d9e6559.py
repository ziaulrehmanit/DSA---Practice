class Solution:
    def canJump(self, nums):
        max_jump = 0
        for i, jump in enumerate(nums):
            if i > max_jump:
                return False

            max_jump = max(max_jump, i + jump)

        return True
