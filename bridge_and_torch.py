class Solution:
    def minTime(self, times):
        times.sort()
        n = len(times)
        ans = 0

        while n > 3:
            a = times[0]
            b = times[1]
            y = times[n - 2]
            z = times[n - 1]

            ans += min(a + 2 * b + z, 2 * a + y + z)
            n -= 2

        if n == 3:
            ans += times[0] + times[1] + times[2]
        elif n == 2:
            ans += times[1]
        elif n == 1:
            ans += times[0]

        return ans
