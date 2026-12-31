class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        # if the global maximum is larger than total - global minimum, 
        # return the global maxiumum
        # otherwise, return total - global mininum
        globalMax = nums[0]
        curMax = 0

        globalMin = nums[0]
        curMin = 0

        total = 0

        for num in nums:
            curMax = max(num, curMax + num)
            globalMax = max(curMax, globalMax)

            curMin = min(num, curMin + num)
            globalMin = min(curMin, globalMin)

            total += num

        return max(globalMax, total - globalMin) if globalMax > 0 else globalMax