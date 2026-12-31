class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        maxSum = nums[0]
        curSum = 0

        minSum = nums[0]
        curMin = 0

        total = 0

        for num in nums:
            curSum = max(curSum + num, num)
            maxSum = max(curSum, maxSum)

            curMin = min(curMin + num, num)
            minSum = min(curMin, minSum)

            total += num

        if maxSum < 0:
            return maxSum
        else:
            return max(maxSum, total - minSum)