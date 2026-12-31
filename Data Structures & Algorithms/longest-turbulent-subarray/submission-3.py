class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        maxSize = 1

        for i in range(len(arr) - 1):
            if arr[i] == arr[i + 1]:
                continue
            
            if arr[i] > arr[i + 1]:
                sign = '>'
            else:
                sign = '<'

            j = i + 1
            while j < len(arr) - 1:
                if arr[j] == arr[j + 1]:
                    break
                
                if arr[j] > arr[j + 1]:
                    curSign = '>'
                else:
                    curSign = '<'

                if sign == curSign:
                    break

                sign = curSign
                j += 1

            maxSize = max(maxSize, j - i + 1)

        return maxSize