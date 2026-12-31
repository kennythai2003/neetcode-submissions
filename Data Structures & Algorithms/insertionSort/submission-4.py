# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        # list for the intermediate steps
        output = []

        # traverse through the entire array
        for i in range(len(pairs)):
            # keeps the iterations in bounds with the j + 1
            j = i

            # sorts the number to the respective index within subarray
            while j > 0 and pairs[j-1].key > pairs[j].key:
                tmp = pairs[j-1]
                pairs[j-1] = pairs[j]
                pairs[j] = tmp
                j -= 1

            # make a copy of the intermediate state for the output
            output.append(pairs[:])
        return output