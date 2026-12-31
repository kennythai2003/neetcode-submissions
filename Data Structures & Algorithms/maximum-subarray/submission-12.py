class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        globalMax = nums[0]
        curMax = 0

        for num in nums:
            curMax = max(curMax + num, num)
            globalMax = max(curMax, globalMax)

        return globalMax