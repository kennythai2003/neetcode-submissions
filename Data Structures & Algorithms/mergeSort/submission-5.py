# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.mergeSortHelper(pairs, 0, len(pairs) - 1)

    # parent function
    def mergeSortHelper(self, pairs: List[Pair], s: int, e: int) -> List[Pair]:
        # base case
        # if the array is of size 1 or 0 (basically), the list is already sorted
        if e - s <= 0:
            return pairs

        # however, that never happens </3, so we have to do more stuff

        # first, define a middle, so we can recursively split the array
        # until we get to n sub-lists of size 1
        m = (s + e) // 2

        # now we have a middle, we can recursively call mergeSortHelper again to
        # finish the job
        # note: never overlap the middle index unless you want infinite recursion
        self.mergeSortHelper(pairs, s, m)       # left
        self.mergeSortHelper(pairs, m + 1, e)   # right

        # ok now this assumes that we called the recursive function a LOT and we're
        # down to where we can finally merge the lists using the worker!
        self.merge(pairs, s, m, e)

        # wow i just came back from merge. anyways, since merge sorted the array in place,
        # we can just return the original array!
        return pairs

    # the worker </3 the slave </3 the blue collar </3
    # this dude's job is simply to sort from s to e (start to end).
    # at this point, we have not used any space, so the space complexity is O(1).
    # however, in order to sort the array via merge sort, we will have to make
    # a copy of the Left and Right array, compare the values of the two, and then
    # write directly to arr, which will be sorted at the end.
    def merge(self, arr: List[Pair], s: int, m: int, e: int) -> None:
        # make copies of the left and right array that we are sorting so we can
        # compare them without losing the values we are replacing
        L = arr[s:m + 1]       # need m + 1 because the way splice works. 0:1 means only index 0.
        R = arr[m + 1:e + 1]   # we already passed e as len(pairs) - 1 in, so we need to compensate for that

        # create two pointers to track which value of the L and R array we're comparing
        i, j = 0, 0

        # create one pointer to track what index of the main array we are writing to
        k = s   # s because that's the start of the index that we're sorting!!!

        # this is going to run until one of the arrays run out of numbers
        while i < len(L) and j < len(R):
            # if L[i] is less than R[j], write it to the main array! it will be sorted by nature
            if L[i].key <= R[j].key:
                arr[k] = L[i]
                i += 1  # remember to increment the pointer!
            else:
                arr[k] = R[j]
                j += 1  # remember to increment the pointer!!
            k += 1  # remember to increment the pointer!!!

        # one of the arrays will ALWAYS run out of numbers before the other.
        # so then, we just add the rest of the numbers from the array with
        # numbers left into the main array
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
            
        # ok! we're done sorting
        # no return value because we sort in-place.
        