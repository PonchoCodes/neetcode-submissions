class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # Keep track of the biggest number seen so far
        biggestNumber = -1
        # Go from right to left so that we know the numbers we need already
        for i in range(len(arr), -1, -1):
            # Update our biggest number on each step
            if arr[i] > biggestNumber:
                biggestNumber = arr[i]
            arr[i] = biggestNumber
        # Take care of the -1 
        arr[len(arr) - 1] = -1

        #End
        return arr
        
            
