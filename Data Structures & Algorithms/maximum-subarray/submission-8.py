class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSub = nums[0]

        for i in range(len(nums)):
            cur = 0
            for j in range(i, len(nums)):
                cur += nums[j]

                if cur > maxSub:
                    maxSub = cur

        return maxSub