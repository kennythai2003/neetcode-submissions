class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        res = 0

        for i in range(len(arr) - k + 1):
            windowSum = 0
            for j in range(i, i + k):
                windowSum += arr[j]

            avg = windowSum // k
            if avg >= threshold:
                res += 1

        return res