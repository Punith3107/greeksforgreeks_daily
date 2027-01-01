from bisect import bisect_right

class Solution:
    def minDecreasingSub(self, arr):
        tails=[]
        for x in arr:
            i=bisect_right(tails,x)
            if i==len(tails):
                tails.append(x)
            else:
                tails[i]=x
        return len(tails)
