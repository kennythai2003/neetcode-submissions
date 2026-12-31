class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # input:    array of numbers
        # output:   new array called ans
        #           ans is concatenation of two nums arrays

        # solution 1:
        # ans = nums
        # ans[len(ans):] = nums
        # return ans

        # solution 2:
        # ans = nums
        # ans.extend(nums)
        # return ans

        # solution 3:
        # ans = []
        # for _ in range(2):
        #     for num in nums:
        #         ans.append(num)
        # return ans

        # solution 4:
        n = len(nums)
        ans = [0] * (2 * n)
        for i, num in enumerate(nums):
            ans[i] = ans[i + n] = num
        return ans