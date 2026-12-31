class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones.sort()

        while len(stones) > 1:
            # if stones are the same weight
            if stones[len(stones) - 1] == stones[len(stones) - 2]:
                stones.pop()
                stones.pop()
            elif stones[len(stones) - 1] > stones[len(stones) - 2]:
                stones[len(stones) - 2] = stones[len(stones) - 1] - stones[len(stones) - 2]
                stones.pop()
            stones.sort()

        if stones:
            return stones[0]
        else:
            return 0