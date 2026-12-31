class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff = {}

        for i, n in enumerate(nums):

            diffe = target - n
            if diffe in diff: 
                return [diff[diffe], i]
            diff[n] = i