class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [0] * len(nums)
        suffix = [0] * len(nums)
        res = [0] * len(nums)

        prefix[0] = nums[0]
        suffix[-1] = nums[-1]

        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] * nums[i]

        for i in range(len(nums) - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i]

        # n: 1 2 1 2 1 2
        # p: 1 2 2 4 4 8
        # s: 8 8 4 4 2 2

        res[0] = suffix[1]
        res[-1] = prefix[len(nums) - 2]

        for i in range(1, len(nums) - 1):
            res[i] = prefix[i - 1] * suffix[i + 1]

        return res