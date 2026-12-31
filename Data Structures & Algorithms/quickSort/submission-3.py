# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        self.quickSortHelper(pairs, 0, len(pairs) - 1)
        return pairs

    def quickSortHelper(self, arr: List[Pair], s: int, e: int) -> None:
        if e - s <= 0:
            return

        # define the pivot and left pointer
        pivot = arr[e]
        left_ptr = s

        # sorting!
        for i in range(s, e):
            if arr[i].key < pivot.key:
                # swap ptr and i value, increment ptr value
                arr[left_ptr], arr[i] = arr[i], arr[left_ptr]
                left_ptr += 1
            
        # swap the pivot with the left pointer
        arr[left_ptr], arr[e] = pivot, arr[left_ptr]

        # recursive call! (left and right)
        self.quickSortHelper(arr, s, left_ptr - 1)
        self.quickSortHelper(arr, left_ptr + 1, e)