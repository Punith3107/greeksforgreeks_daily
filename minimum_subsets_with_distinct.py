class Solution:
    def minSubsets(self, arr):
        freq = {}
        ans = 0

        for x in arr:
            freq[x] = freq.get(x, 0) + 1
            ans = max(ans, freq[x])

        return ans
