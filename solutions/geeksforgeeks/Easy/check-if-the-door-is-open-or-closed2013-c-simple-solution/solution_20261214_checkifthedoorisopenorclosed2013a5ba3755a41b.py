import math
class Solution:
    def checkDoorStatus(self, n: int) -> list[int]:
        ans = [0] * n
        for i in range(1, math.isqrt(n) + 1):
            ans[i* i - 1] = 1
        return ans
