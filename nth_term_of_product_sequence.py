class Solution:
    def findNthTerm(self, n, arr):
        mod = 10**9 + 7
        k = len(arr)
        dp = [x % mod for x in arr]

        for i in range(k, n + 1):
            x = 1
            for j in range(i - k, i):
                x = (x * dp[j]) % mod
            dp.append(x)

        return dp[n]
