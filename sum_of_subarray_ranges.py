class Solution:
    def subarrayRanges(self, arr):
        n = len(arr)
        stack = []
        left_max = [0] * n
        right_max = [0] * n
        left_min = [0] * n
        right_min = [0] * n

        for i in range(n):
            while stack and arr[stack[-1]] <= arr[i]:
                stack.pop()
            left_max[i] = i - stack[-1] if stack else i + 1
            stack.append(i)

        stack = []

        for i in range(n - 1, -1, -1):
            while stack and arr[stack[-1]] < arr[i]:
                stack.pop()
            right_max[i] = stack[-1] - i if stack else n - i
            stack.append(i)

        stack = []

        for i in range(n):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            left_min[i] = i - stack[-1] if stack else i + 1
            stack.append(i)

        stack = []

        for i in range(n - 1, -1, -1):
            while stack and arr[stack[-1]] > arr[i]:
                stack.pop()
            right_min[i] = stack[-1] - i if stack else n - i
            stack.append(i)

        maximum = 0
        minimum = 0

        for i in range(n):
            maximum += arr[i] * left_max[i] * right_max[i]
            minimum += arr[i] * left_min[i] * right_min[i]

        return maximum - minimum
