class Solution:
    def pointCounts(self,n,intervals):
        arr=[0]*n

        for l,r,count in intervals:
            arr[l]+=count
            if r+1<n:
                arr[r+1]-=count

        for i in range(1,n):
            arr[i]+=arr[i-1]

        return arr
