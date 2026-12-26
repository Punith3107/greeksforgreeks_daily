class Solution:
    def minDeques(self, arr):
        n = len(arr)
        # Sort by value and keep original indices
        pos = [idx for _, idx in sorted((val, i) for i, val in enumerate(arr))]

        deques = 1
        direction = -1  # -1 = going down (decreasing index), 1 = going up (increasing index)

        for i in range(1, n):
            if direction == -1:
                if pos[i] > pos[i - 1]:
                    direction = 1  # bottom of the V reached, switch to going up
            else:
                if pos[i] < pos[i - 1]:
                    deques += 1    # broke the V-shape, start a new deque
                    direction = -1

        return deques
