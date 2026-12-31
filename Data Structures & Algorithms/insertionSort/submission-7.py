# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        # intermediate sorting snapshot
        output = []

        # go through the whole loop!
        for i in range(len(pairs)):
            # every loop, move the index at i to where it's supposed to go
            j = i
            while j > 0:
                if pairs[j - 1].key > pairs[j].key:
                    pairs[j - 1], pairs[j] = pairs[j], pairs[j - 1]
                j -= 1
            output.append(pairs[:])

        return output