class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # one pass hash map
        hash_map = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in hash_map and hash_map[diff] != i:
                return [hash_map[diff], i]
            hash_map[nums[i]] = i
        
        return []