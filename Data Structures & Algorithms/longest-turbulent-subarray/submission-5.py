class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        # always gonna be at least of size 1
        maxSize = 1

        # iterate from the start of every index
        for i in range(len(arr) - 1):
            # if two adj elements are equal, go next
            if arr[i] == arr[i + 1]:
                continue

            # set the initial sign to a variable
            if arr[i] > arr[i + 1]:
                sign = '>'
            else:
                sign = '<'

            # find the longest turbulent subarray!!!
            j = i + 1
            while j < len(arr) - 1:
                # if the next two adj elements are equal, go next
                if arr[j] == arr[j + 1]:
                    break

                # set the next signs
                if arr[j] > arr[j + 1]:
                    curSign = '>'
                else:
                    curSign = '<'

                # if not turbulent, break
                if sign == curSign:
                    break

                # swap the sign
                sign = curSign
                j += 1

            # once we get here, we know that the next
            # values in the while loop indicate that
            # the next value isn't turbulent. 
            maxSize = max(maxSize, j - i + 1)
        
        return maxSize