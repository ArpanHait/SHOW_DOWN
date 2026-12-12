class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        nums.sort(reverse=True)
        i,j=0,0
        s=0
        while j<len(nums):
            s+=nums[j]
            if((nums[i]*(j-i+1))-s > k):
                s-=nums[i]
                i+=1
            j+=1

        return j-i