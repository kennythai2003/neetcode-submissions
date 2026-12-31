class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        L = 0
        R = 1
        maxSize = 1
        prevSign = ''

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