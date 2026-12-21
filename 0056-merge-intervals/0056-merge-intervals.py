class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        if not intervals:
            return intervals

        intervals.sort(key=lambda x: x[0])

        s=0
        for i in range(1, len(intervals)):
            if(intervals[s][1]>=intervals[i][0]):
                intervals[s][1]=max(intervals[s][1],intervals[i][1])
            else:
                s+=1
                intervals[s]=intervals[i]

        del intervals[s + 1: ]
        return intervals
