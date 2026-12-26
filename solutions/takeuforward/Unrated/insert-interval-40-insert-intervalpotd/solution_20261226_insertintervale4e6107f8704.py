class Solution:
    def insertNewInterval(self, Intervals, newInterval):
        res = []
        i, n = 0, len(Intervals)
        start, end = newInterval

        while i < n and Intervals[i][1] < start:
            res.append(Intervals[i])
            i += 1

        while i < n and Intervals[i][0] <= end:
            start = min(start, Intervals[i][0])
            end = max(end, Intervals[i][1])
            i += 1
        res.append([start, end])

        while i < n:
            res.append(Intervals[i])
            i += 1

        return res
