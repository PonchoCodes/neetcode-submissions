class Solution:
    def isValid(self, s: str) -> bool:
        #Loop setup
        size = len(s)
        count = 1
        isFalse = False
        while count <= size/2:
            # Check if it closes
            if s.pop() != s[-count]:
                isFalse == True
            count += 1
        if isFalse != True:
            return True
    