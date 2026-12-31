class Solution:
    def sumofproduct(self, n: int) -> int:
        total_sum = 0
        left = 1

        while left <= n:
            y = n // left
            right = n // y
            range_sum = (right * (right + 1) - (left - 1) * left) // 2
            total_sum += y * range_sum
            left = right + 1

        return total_sum
