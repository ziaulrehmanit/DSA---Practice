import math

class Solution:
    def isFibonacci(self, n):
        def is_perfect_square(x):
            s = math.isqrt(x)
            return s * s == x

        return is_perfect_square(5 * n * n + 4) or is_perfect_square(5 * n * n - 4)
