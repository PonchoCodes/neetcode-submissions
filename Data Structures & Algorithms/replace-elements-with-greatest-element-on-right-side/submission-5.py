class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            # Loop through all remaining numbers
            count = 1
            # There is a 0 on the test for no reason... 
            biggestNumber = -1
            # While I am in my list
            while count < (len(arr) - i):
                # It always gets replaced by the biggest number to its right! Not only that I was comparing against the first number to its right instead of the biggest. 
                if biggestNumber < arr[i + count]:
                    biggestNumber = arr[i + count]
                    arr[i] = biggestNumber
                # Wrong indent on the increase --> Infinite loop
                count += 1
                 # Exit condition if last element
            if i == (len(arr) - 1):
                arr[i] = -1
                return arr

