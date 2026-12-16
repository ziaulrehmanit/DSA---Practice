class Solution:
    def lcs(self, str1: str, str2: str) -> int:
        if len(str1) < len(str2):
            str1, str2 = str2, str1

        dp = [0] * (len(str2) + 1)

        for c1 in str1:
            prev_diag = 0
            for j, c2 in enumerate(str2):
                temp = dp[j + 1]
                if c1 == c2:
                    dp[j + 1] = prev_diag + 1
                else:
                    if dp[j] > dp[j + 1]:
                        dp[j + 1] = dp[j]
                prev_diag = temp

        return dp[-1]
