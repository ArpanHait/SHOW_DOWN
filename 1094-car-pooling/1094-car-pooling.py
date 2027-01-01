class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        trips.sort(key=lambda x: x[1])

        i,j=0,0
        c=trips[0][0]
        if c>capacity:
            return False

        while j<len(trips)-1:
            for i in range(j+1):
                if trips[i][2]<=trips[j+1][1]:
                    c-=trips[i][0]
                    trips[i][0]=0
            c+=trips[j+1][0]
            j+=1

            if(c>capacity and c!=capacity):
                return False

        return True
                