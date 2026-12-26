class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # Keep track of the biggest number seen so far
        biggestNumber = -1
        # Go from right to left so that we know the numbers we need already, # Arr - 1 because of 0 index
        for i in range((len(arr) - 1), -1, -1):
            # Store orginal number before replacing it.
            original = arr[i] 
            # Set number to biggest number to its rigth
            arr[i] = biggestNumber
            # Update our biggest number on each step
            if original > biggestNumber:
                biggestNumber = original
        #End
        return arr
        
            
