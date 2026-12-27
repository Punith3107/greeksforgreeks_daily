class Solution:
    def bitonicArray(self, n, l, r):
        max_len = 2 * (r - l) + 1
        if n < 3 or n > max_len:
            return [-1]

        peak = r
        left_len = max(2, n - (r - l))
        right_len = n - left_len

        left = [peak - i for i in range(left_len - 1, -1, -1)]
        right = [peak - i for i in range(1, right_len + 1)]

        return left + right
