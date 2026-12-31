class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minimumLength = float('inf')

        for i in range(len(nums)):
            windowSum = 0
            for j in range(i, len(nums)):
                windowSum += nums[j]
            
                if windowSum >= target:
                    minimumLength = min(minimumLength, j - i + 1)
                    break

        return minimumLength if minimumLength != float('inf') else 0