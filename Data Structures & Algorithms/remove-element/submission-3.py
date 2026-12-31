class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # inputs:   nums (int array)
        #           val (int)

        # output:   int (unique numbers)
        #           nums = nums - all occurences of val

        # notes: first k elements of nums must only contain elements not equal to val

        # constraints:  0 <= length of nums <= 100
        #               0 <= nums[i] <= 50, each number is between 0 and 50
        #               0 <= val <= 100   , the value to get rid of is between 0 and 100

        # write all of the "good" numbers
        writeloc = 0
        for idx in range(len(nums)):
            if nums[idx] != val:
                nums[writeloc] = nums[idx]
                writeloc += 1
        return writeloc










