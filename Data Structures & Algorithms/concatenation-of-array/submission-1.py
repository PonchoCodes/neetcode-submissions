class Solution:
    # Loop Solution because doing nums + nums felt trivial
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # Initialize a list double the size of nums
        ans = [0] * (2 * len(nums))
        for index in range(len(ans)):
            # We use modulus to get the remainder and so that we keep cycling through the original list
            ans[index] = nums[index % len(nums)]
        return ans