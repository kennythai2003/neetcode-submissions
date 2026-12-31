class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # two pass hash map
        hash_map = {} # key, value | number, index
        for i in range(len(nums)):
            # store the actual number as the key for easy lookup
            # store the index as the value
            hash_map[nums[i]] = i

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in hash_map and hash_map[diff] != i:
                return [i, hash_map[diff]]

                