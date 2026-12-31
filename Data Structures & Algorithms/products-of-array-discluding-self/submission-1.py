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

        output = [0] * len(nums)
        for idx, num in enumerate(nums):
            if zeros:
                if num == 0:
                    output[idx] = product
                else:
                    output[idx] = 0
                    
            else:
                output[idx] = product // num

        return output