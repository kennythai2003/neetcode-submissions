class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        res = 0
        curSum = sum(arr[:k])
        
        L = 0
        R = k - 1

        while R < len(arr) - 1:
            if curSum // k >= threshold:
                res += 1
                
            curSum -= arr[L]
            curSum += arr[R + 1]

            L += 1
            R += 1

        if curSum // k >= threshold:
            res += 1
        
        return res

        # k = 3
        # threshold = 2
            
        # 1 2 3 4 5