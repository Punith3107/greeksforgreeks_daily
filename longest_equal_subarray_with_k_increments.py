from collections import deque

class Solution:
    def longestEqualK(self,arr,k):
        q=deque()
        left=0
        total=0
        ans=0

        for right,x in enumerate(arr):
            total+=x

            while q and arr[q[-1]]<=x:
                q.pop()

            q.append(right)

            while arr[q[0]]*(right-left+1)-total>k:
                total-=arr[left]

                if q[0]==left:
                    q.popleft()

                left+=1

            ans=max(ans,right-left+1)

        return ans
