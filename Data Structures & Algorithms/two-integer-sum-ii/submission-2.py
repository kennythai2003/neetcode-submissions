class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Time complexity: O(n), where n is the number of elements
        # Space complexity: O(1) because there's only a constant
        #   amount of space being used.

        # left and right pointer technique. only works because
        #   the array is in non-decreasing order and there is
        #   a guaranteed answer
        L = 0
        R = len(numbers) - 1

        while L < R:
            if numbers[L] + numbers[R] > target:
                R -= 1
            elif numbers[L] + numbers[R] < target:
                L += 1
            else:
                return [L + 1, R + 1]