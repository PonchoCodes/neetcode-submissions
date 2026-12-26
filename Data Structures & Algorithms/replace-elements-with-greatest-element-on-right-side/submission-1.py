class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            # Loop through all remaining numbers
            count = 0
            while count < (len(arr) - i):
                # Exit condition if last element
                if i == (len(arr) - 1):
                    arr[i] = -1
                    return arr
                # It always gets replaced by the biggest number to its right! so its arr[i + 1]
                elif arr[i + 1] < arr[i + count]:
                    arr[i] = arr[i + count]
                # Wrong indent on the increase --> Infinite loop
                count += 1
