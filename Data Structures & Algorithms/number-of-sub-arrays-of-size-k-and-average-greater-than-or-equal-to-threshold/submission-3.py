class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        res = 0
        windowSum = sum(arr[:k])
        
        L = 0
        R = k - 1

        while R < len(arr) - 1:
            if windowSum // k >= threshold:
                res += 1
                
            windowSum -= arr[L]
            windowSum += arr[R + 1]

            L += 1
            R += 1

        if windowSum // k >= threshold:
            res += 1
        
        return res
