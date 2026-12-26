class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # Tracker for real numbers
        k = 0
        # Iterate through numbers
        for i in range(len(list)):
            # If the number is real (not the value we are deleting)
            if nums[i] != val:
                #Add it to the front
                nums[k] = nums[i]
                k += 1
        return k
            