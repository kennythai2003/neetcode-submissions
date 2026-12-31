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

        # if all values are negative, return the largest negative number
        # we know that if the global max is negative, there was not
        # a single positive number in the array, meaning that that's the
        # largest subarray we can get
        if globalMax < 0:
            return globalMax
        else:
            return max(globalMax, total - globalMin)
