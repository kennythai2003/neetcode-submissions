class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # input: list of numbers
        # output: list of numbers without any duplicates


        seen = set()
        writeloc = 0

        for i in range(len(nums)):
            if nums[i] not in seen:
                seen.add(nums[i])
                nums[writeloc] = nums[i]
                writeloc += 1
        return writeloc