class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L = 0
        R = 0

        curSum = 0
        minLen = float('inf')

        # target = 10
        # [2, 1, 5, 1, 5, 3]

        while R < len(nums):
            if curSum < target:
                curSum += nums[R]
                R += 1

            while curSum >= target:
                minLen = min(minLen, R - L)
                curSum -= nums[L]
                L += 1

        return minLen if minLen != float('inf') else 0