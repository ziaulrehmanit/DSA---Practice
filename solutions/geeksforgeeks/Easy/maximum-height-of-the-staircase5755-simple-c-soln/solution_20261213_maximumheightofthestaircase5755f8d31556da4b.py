import math

class Solution:
    def maxHeight(self, n: int) -> int:
        return int((-1 + math.isqrt(1 + 8 * n)) // 2)
