class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # time complexity: O(n), where n is len(nums)
        # space complexity: O(1)

        # two pointer technique
        L = R = 0
        n = len(nums)

        # while R is in bounds
        while R < n:
            # make L = R
            nums[L] = nums[R]
            # increment R to a new unique value
            while R < n and nums[R] == nums[L]:
                R += 1
            # update L pointer to write
            L += 1

        return L