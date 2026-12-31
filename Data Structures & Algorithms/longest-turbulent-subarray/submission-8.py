class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        # initialize these variables (self explanatory)
        L = 0
        R = 1
        maxSize = 1
        prevSign = ''

        # go through the entire array one time
        # there are three cases
        #   1. >
        #   2. <
        #   3. =
        while R < len(arr):
            if arr[R - 1] > arr[R] and prevSign != '>':
                maxSize = max(maxSize, R - L + 1)
                prevSign = '>'
                R += 1
            elif arr[R - 1] < arr[R] and prevSign != '<':
                maxSize = max(maxSize, R - L + 1)
                prevSign = '<'
                R += 1
            else:
                if arr[R - 1] == arr[R]:
                    R += 1
                L = R - 1
                prevSign = ''

        return maxSize