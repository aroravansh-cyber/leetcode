class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        C = [0] * (n + 1)
        for i in range(n):
            C[i + 1] = C[i] + cost[i]
        dp = [0] + [float('inf')] * n
        p = 0
        for j in range(1, n + 1):
            p += nums[j - 1]
            for i in range(j):
                dp[j] = min(dp[j], dp[i] + p*(C[j] - C[i]) + k * (C[n] - C[i]))
        return dp[n]