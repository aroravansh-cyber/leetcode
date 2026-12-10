class Solution:
    def arrayChange(self, nums, operations):
        pos = [0] * 1000001
        for i, x in enumerate(nums):
            pos[x] = i
        for a, b in operations:
            i = pos[a]
            nums[i] = b
            pos[b] = i
        return nums