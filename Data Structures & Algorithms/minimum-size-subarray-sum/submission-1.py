class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        l = 0
        r = 0
        minLen = len(nums) + 1
        sum = 0
        while r < len(nums):
            sum += nums[r]
            while sum >= target:
                minLen = min(minLen, r - l + 1)
                sum -= nums[l]
                l += 1
            r += 1
            
        return minLen if minLen != len(nums) + 1 else 0
        