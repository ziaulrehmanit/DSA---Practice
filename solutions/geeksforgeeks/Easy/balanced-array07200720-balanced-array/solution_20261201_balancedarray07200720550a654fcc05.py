class Solution:
    def minValueToBalance(self, arr: list[int]) -> int:
        mid = len(arr) // 2
        left_sum = 0
        right_sum = 0

        for i in range(mid):
            left_sum += arr[i]
            right_sum += arr[i + mid]

        return abs(left_sum - right_sum)
