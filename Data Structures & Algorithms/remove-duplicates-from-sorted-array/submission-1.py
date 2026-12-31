class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        writeIdx = 0

        seen = set()

        for i in range(len(nums)):
            if nums[i] not in seen:
                seen.add(nums[i])
                nums[writeIdx] = nums[i]
                writeIdx += 1

        nums[:] = nums[:writeIdx]
        
        return writeIdx + 1

        # seen = {
        #     1
        #     2
        #     3
        # }
        #        w  i
        # [1, 2, 2, 3, 4, 5]