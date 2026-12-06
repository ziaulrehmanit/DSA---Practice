class Solution:
    def sumOfGP(self, n, a, r):
        return n * a if r == 1 else (a * (r ** n - 1)) // (r - 1)
