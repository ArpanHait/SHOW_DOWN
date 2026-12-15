class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        j,i=0,0
        maxx=0
        ans=0
        freq={}

        while j<len(s):
            freq[s[j]]=freq.get(s[j], 0)+1
            maxx=max(maxx, freq[s[j]])
            
            if(j-i+1)-maxx >k:
                freq[s[i]]-=1
                i+=1
            ans =max(ans, j-i+1)
            j+=1

        return ans

        