class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # first we sort on starting points
        intervals.sort()

        res = 0
        prevEnd = intervals[0][1]
        for interval in intervals[1:]:
            # check where they overlap
            end = interval[1]
            start = interval[0]
            if start < prevEnd:
                res += 1
                prevEnd = min(prevEnd, end)
            else:
                prevEnd = end
        return res
