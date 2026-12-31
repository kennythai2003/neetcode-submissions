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
        ans = []

        for _ in range(2):
            for num in nums:
                ans.append(num)

        return ans

