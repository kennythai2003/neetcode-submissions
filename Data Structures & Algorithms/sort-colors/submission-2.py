class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        counts = defaultdict(int)

        for num in nums:
            counts[num] += 1

        # [1, 0, 1, 2]
        # {
        #   0: 1,
        #   1: 2,
        #   2: 1,
        # }

        counts = dict(sorted(counts.items()))

        i = 0
        for key, value in counts.items():
            for _ in range(value):
                nums[i] = key
                i += 1