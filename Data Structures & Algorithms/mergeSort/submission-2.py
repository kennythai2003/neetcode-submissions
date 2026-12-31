# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        if not pairs:
            return []
        return self.mergeSortHelper(pairs, 0, len(pairs) - 1)

    def mergeSortHelper(self, pairs: List[Pair], s: int, e: int) -> List[Pair]:
        if e - s <= 0:
            return [pairs[s]]

        # [0, 1, 2, 3, 4]
        # s = 2, e = 4
        
        m = ((e - s) // 2) + s
        l = self.mergeSortHelper(pairs, s, m)
        r = self.mergeSortHelper(pairs, m + 1, e)

        return self.merge(l, r)

    def merge(self, l: List[Pair], r: List[Pair]) -> List[Pair]:
        output = [None] * (len(l) + len(r))
        l_ptr = 0
        r_ptr = 0
        o_ptr = 0
        while l_ptr < len(l) and r_ptr < len(r):
            if l[l_ptr].key <= r[r_ptr].key:
                output[o_ptr] = l[l_ptr]
                l_ptr += 1
                o_ptr += 1
            else:
                output[o_ptr] = r[r_ptr]
                r_ptr += 1
                o_ptr += 1
        while l_ptr < len(l):
            output[o_ptr] = l[l_ptr]
            l_ptr += 1
            o_ptr += 1
        while r_ptr < len(r):
            output[o_ptr] = r[r_ptr]
            r_ptr += 1
            o_ptr += 1

        return output