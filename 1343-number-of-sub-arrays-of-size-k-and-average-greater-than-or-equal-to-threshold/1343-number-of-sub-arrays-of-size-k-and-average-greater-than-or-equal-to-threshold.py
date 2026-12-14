class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        i=0
        j=k
        avg=0
        summ=sum(arr[:k])
        if(summ//k)>=threshold:
            avg += 1
        while j<len(arr):
            summ=summ+arr[j]-arr[i]
            if(summ//k)>=threshold:
                avg+=1
            i+=1
            j+=1

        return avg