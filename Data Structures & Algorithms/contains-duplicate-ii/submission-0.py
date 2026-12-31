class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        # k = 3


        # L     R
        # 0 1 2 3 4 5
        for L in range(len(nums)):
            for R in range(L + 1, min(len(nums), L + k + 1)):
                if nums[L] == nums[R]:
                    return True
        return False
