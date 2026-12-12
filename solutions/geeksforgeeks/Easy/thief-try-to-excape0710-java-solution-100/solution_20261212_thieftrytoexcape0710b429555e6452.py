class Solution:
    def totalJumps(self, arr, x, y):
        ans = 0
        net_climb = x - y

        for wall in arr:
            if wall <= x:
                ans += 1
            else:
                remaining = wall - x
                ans += 1 + (remaining + net_climb - 1) // net_climb

        return ans
