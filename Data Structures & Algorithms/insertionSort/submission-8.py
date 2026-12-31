# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        output = []

        # j
        # i
        # 4 3 2 1
        
        for i in range(len(pairs)):
            j = i

            while j > 0:
                if pairs[j].key < pairs[j - 1].key:
                    # swap
                    pairs[j], pairs[j - 1] = pairs[j - 1], pairs[j]
                
                j -= 1

            output.append(pairs[:])
        
        return output