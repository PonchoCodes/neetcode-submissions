class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # Remove all my vals, leaves a bunch of nones.
        for index in range(len(nums)):
            if nums[index] == val:
                nums[index] = None
        # Iterate until I find first none, get its index, 
        noneIndex = None
        toRemoveCount = 0
        for index in range(len(nums)):
            value = nums[index] 
            if value == None and noneIndex == None:
                noneIndex = index
                toRemoveCount = 1
        #then count how many nones before first number, 
            elif value == None and noneIndex != None:
                toRemoveCount += 1
        # then move back rest of values by none count and restart none count) 
            else: 
                nums[index - toRemoveCount] = value
        # And I forgot the return ugh
        return len(nums) - toRemoveCount
    # This is awful. 
            # And it only works because my reset is broken /:
                # I was thinking in distance as opposed to position
        
            