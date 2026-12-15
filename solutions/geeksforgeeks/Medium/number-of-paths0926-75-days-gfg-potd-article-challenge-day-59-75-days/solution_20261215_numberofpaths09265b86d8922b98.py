class Solution:
    def numberOfPaths(self, m, n):
        N = m + n - 2
        r = min(m, n) - 1
        ans = 1

        for i in range(1, r + 1):
            ans = ans * (N - r + i) // i

        return ans
