# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        start, end = 0, len(pairs)
        return self._mergeSort(pairs, start, end)
        
    def _mergeSort(self, pairs: List[Pair], start: int, end: int):
        if end - start <= 1:
            return pairs

        middle = (start + end) // 2

        self._mergeSort(pairs, start, middle)
        self._mergeSort(pairs, middle, end)

        self._merge(pairs, start, middle, end)

        return pairs

    def _merge(self, arr: List[Pair], start: int, middle: int, end: int):
        l = arr[start:middle]
        r = arr[middle:end]

        i, j, k = 0, 0, start

        while i < len(l) and j < len(r):
            if l[i].key <= r[j].key:
                arr[k] = l[i]
                i += 1
            else:
                arr[k] = r[j]
                j += 1
            k += 1

        while i < len(l):
            arr[k] = l[i]
            i += 1
            k += 1
        
        while j < len(r):
            arr[k] = r[j]
            j += 1
            k +=1










