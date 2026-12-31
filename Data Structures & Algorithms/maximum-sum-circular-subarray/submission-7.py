class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        globalMax = nums[0]
        curMax = 0

        globalMin = nums[0]
        curMin = 0

        total = 0

        for num in nums:
            curMax = max(curMax + num, num)
            globalMax = max(curMax, globalMax)

            curMin = min(curMin + num, num)
            globalMin = min(curMin, globalMin)

            total += num
        
        if globalMax < 0:
            return globalMax
        else:
            return max(globalMax, total - globalMin)