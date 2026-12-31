class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSub = nums[0]
        curSub = 0

        for num in nums:
            curSub = max(curSub, 0) + num
            maxSub = max(curSub, maxSub)
        
        return maxSub