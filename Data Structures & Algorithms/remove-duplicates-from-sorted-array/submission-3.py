class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # Time complexity: O(n)
        # Space complexity: O(1)

        # L to be the second element
        L = 1

        # L pointer is the element we are going to overwrite
        #   .. we always increment it to the next pointer
        for R in range(1, len(nums)):
            if nums[R - 1] != nums[R]:
                nums[L] = nums[R]
                L += 1

        return L