class Solution:
    def intervalIntersection(self, firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:
        result=list()
        i,j=0,0

        while i<len(firstList) and j<len(secondList):
            s1,e1= firstList[i]
            s2,e2= secondList[j]

            s=max(s1,s2)
            e=min(e1,e2)

            if s<=e:
                result.append([s,e])
            if e1<e2:
                i+=1
            else:
                j+=1
            
        return result
        
