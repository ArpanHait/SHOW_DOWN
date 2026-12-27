class Solution:
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: (x[0],-x[1]))
        c,e=0,0
        for s,r in intervals:
            if r>e:
                c+=1
                e=r
        return c
        