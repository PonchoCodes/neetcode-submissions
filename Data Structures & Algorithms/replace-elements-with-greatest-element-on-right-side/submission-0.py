class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            # Loop through all remaining numbers
            count = 0
            while count < (len(arr) - i):
                # Exit condition if last element
                if i == len(arr):
                    arr[i] = -1
                    return arr
                elif arr[i] < arr[i + count]:
                    arr[i] = arr[i + count]
                    count += 1
