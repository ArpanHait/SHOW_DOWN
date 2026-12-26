class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:
        meetings.sort(key=lambda x: x[0])

        i,j=0,0
        s=0
        for i in range(1, len(meetings)):
            if(meetings[s][1]>=meetings[i][0]):
                meetings[s][1]=max(meetings[s][1], meetings[i][1])
            else:
                s+=1
                meetings[s]=meetings[i]
        del meetings[s+1:]
        
        s=meetings[0][0]-1
        while j<len(meetings)-1:
            s+=(meetings[j+1][0]-meetings[j][1]-1)
            j+=1
        s+=days-meetings[-1][1]

        return s

        

        