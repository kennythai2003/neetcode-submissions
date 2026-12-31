class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L, curSum = 0, 0
        minLen = float('inf')

        for R in range(len(nums)):
            curSum += nums[R]

            while curSum >= target:
                minLen = min(minLen, R - L + 1)
                curSum -= nums[L]
                L += 1

        return 0 if minLen == float('inf') else minLen