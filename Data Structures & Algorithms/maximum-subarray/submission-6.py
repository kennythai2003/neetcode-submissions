class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSub = nums[0]
        curSub = 0

        for num in nums:
            curSub += num
            maxSub = max(curSub, maxSub)

            if curSub < 0:
                curSub = 0
            
        return maxSub