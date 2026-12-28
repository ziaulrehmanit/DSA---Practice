class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)
        ans = 0

        stack = []
        for i in range(n + 1):
            while stack and (i == n or arr[stack[-1]] >= arr[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                ans -= arr[mid] * (mid - left) * (i - mid)
            stack.append(i)

        stack.clear()
        for i in range(n + 1):
            while stack and (i == n or arr[stack[-1]] <= arr[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                ans += arr[mid] * (mid - left) * (i - mid)
            stack.append(i)

        return ans
