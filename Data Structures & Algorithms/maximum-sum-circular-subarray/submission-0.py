class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        maxSub = nums[0]
        
        for i in range(len(nums)):
            cur = 0
            for j in range(i, i + len(nums)):
                cur += nums[j % len(nums)]
                maxSub = max(cur, maxSub)
            
        return maxSub