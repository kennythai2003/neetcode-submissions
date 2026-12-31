class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        """
        Naive solution: Hash set, break when duplicate

        Time complexity: O(n)
        Space complexity: O(n)
        """
        seen = set()

        for num in nums:
            if num in seen:
                return num
            seen.add(num)