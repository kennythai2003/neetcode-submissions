# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        self.quickSortHelper(pairs, 0, len(pairs) - 1)

        return pairs
        
    def quickSortHelper(self, arr: List[Pair], s, e) -> None:
        if e - s <= 0:
            return

        pivot = arr[e]
        l_ptr = s

        # sort
        for i in range(s, e):
            if arr[i].key < pivot.key:
                arr[l_ptr], arr[i] = arr[i], arr[l_ptr]
                l_ptr += 1
        
        # swap l_ptr and pivot
        arr[l_ptr], arr[e] = arr[e], arr[l_ptr]

        self.quickSortHelper(arr, s, l_ptr - 1)
        self.quickSortHelper(arr, l_ptr + 1, e)

        

        return