class Solution:
    def subArrayRanges(self, nums):
        n = len(nums)
        total = 0
        for i in range(n):
            low = high = nums[i]
            for j in range(i + 1, n):
                low = min(low, nums[j])
                high = max(high, nums[j])
                total += high - low
        return total