class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = defaultdict(int)
        for num in nums:
            count[num] += 1

        idx = 0
        for val in sorted(count.keys()):
            for _ in range(count[val]):
                nums[idx] = val
                idx += 1