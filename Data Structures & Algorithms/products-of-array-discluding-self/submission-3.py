class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product, zeros = 1, 0
        for num in nums:
            if num == 0:
                zeros += 1
            else:
                product *= num
        if zeros > 1:
            return [0] * len(nums)

        for idx, num in enumerate(nums):
            if zeros:
                if num == 0:
                    nums[idx] = product
                else:
                    nums[idx] = 0
            else:
                nums[idx] = product // num

        return nums