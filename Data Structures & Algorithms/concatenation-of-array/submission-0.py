class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # input:    array of numbers
        # output:   new array called ans
        #           ans is concatenation of two nums arrays

        ans = nums
        ans[len(ans):] = nums

        return ans