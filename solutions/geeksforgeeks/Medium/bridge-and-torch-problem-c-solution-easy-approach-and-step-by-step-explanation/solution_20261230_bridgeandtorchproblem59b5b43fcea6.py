class Solution:
    def minTime(self, times: list[int]) -> int:
        times.sort()
        n = len(times)
        total = 0

        while n >= 4:
            cost1 = times[n - 1] + times[n - 2] + 2 * times[0]
            cost2 = times[n - 1] + 2 * times[1] + times[0]
            total += min(cost1, cost2)
            n -= 2

        if n == 3:
            total += times[0] + times[1] + times[2]
        elif n == 2:
            total += times[1]
        elif n == 1:
            total += times[0]

        return total
