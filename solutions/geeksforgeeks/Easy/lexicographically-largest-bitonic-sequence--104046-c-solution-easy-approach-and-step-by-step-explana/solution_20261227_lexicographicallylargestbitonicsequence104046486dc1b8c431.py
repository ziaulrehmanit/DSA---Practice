class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        if n < 3 or n > 2 * (r - l) + 1:
            return [-1]
            
        right = min(n - 1, r - l + 1)
        left = n - right

        res = []
        for num in range(r - left, r):
            res.append(num)
            
        for num in range(r, r - right, -1):
            res.append(num)
            
        return res
