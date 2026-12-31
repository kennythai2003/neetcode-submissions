# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        # recursive (divide and conquer)

        # base case:
        if len(pairs) <= 1:
            return pairs
        
        # recursive case:
        middle = len(pairs) // 2
        left = self.mergeSort(pairs[:middle])  # left half
        right = self.mergeSort(pairs[middle:])  # right half

        return self.merge(left, right)

    def merge(self, L: List[Pair], R: List[Pair]):
        L_length = len(L)
        R_length = len(R)
        length = L_length + R_length

        output = [Pair(0,0)] * length

        # i = left pointer
        # j = right pointer
        # k = WRITE pointer
        i, j, k = 0, 0, 0

        # output: _ _ _ _
        #         k

        # L: 3 4   # R: 2 3
        #    i          j
        while i < L_length and j < R_length:
            if L[i].key <= R[j].key:
                output[k] = L[i]
                i += 1
                k += 1
            else:
                output[k] = R[j]
                j += 1
                k += 1

        while i < L_length and k < length:
            output[k] = L[i]
            i += 1
            k += 1

        while j < R_length and k < length:
            output[k] = R[j]
            j += 1
            k += 1

        return output















