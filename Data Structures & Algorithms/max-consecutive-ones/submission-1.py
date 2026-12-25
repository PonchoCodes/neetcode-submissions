class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        maxConsecutiveCount = 0
        for number in nums:
            if number == 1:
                count += 1
                if count > maxConsecutiveCount:
                    maxConsecutiveCount = count
            else:
                count = 0
        return maxConsecutiveCount
