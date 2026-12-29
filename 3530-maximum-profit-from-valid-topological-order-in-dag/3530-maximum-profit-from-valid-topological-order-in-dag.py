class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        req = [0] * n
        for a, b in edges:
            req[b] |= 1 << a
        dp = [-1] * (1 << n)
        dp[0] = 0
        for state in range(1 << n):
            if dp[state] < 0:
                continue
            order = state.bit_count() + 1
            for node in range(n):
                bit = 1 << node
                if not state & bit and req[node] & state == req[node]:
                    val = dp[state] + score[node] * order
                    if val > dp[state | bit]:
                        dp[state | bit] = val
        return dp[-1]
