class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = set()
        L = 0

        for R in range(len(nums)):
            # if the size is too big
            if R - L > k:
                window.remove(nums[L])
                L += 1
            
            # if the next number is in the set
            if nums[R] in window:
                return True

            # if all is good
            window.add(nums[R])

        return False