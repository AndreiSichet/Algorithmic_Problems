class Solution:
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:(x[0],-x[1]))
        remain=0
        end_max=0
        for start,end in intervals:
            if end>end_max:
                remain+=1
                end_max=end
        return remain