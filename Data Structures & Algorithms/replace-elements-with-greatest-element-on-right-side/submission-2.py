class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            # Loop through all remaining numbers
            count = 1
            biggestNumber = 0
            while count < (len(arr) - i):
                # Exit condition if last element
                if i == (len(arr) - 1):
                    arr[i] = -1
                    return arr
                # It always gets replaced by the biggest number to its right! Not only that I was comparing against the first number to its right instead of the biggest. 
                elif biggestNumber < arr[i + count]:
                    biggestNumber = arr[i + count]
                    arr[i] = biggestNumber
                # Wrong indent on the increase --> Infinite loop
                count += 1
                
