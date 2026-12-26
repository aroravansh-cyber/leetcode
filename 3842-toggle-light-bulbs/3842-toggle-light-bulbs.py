class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = [0] * 101
        for i in range(len(bulbs)):
            freq[bulbs[i]] += 1
        ans = []
        for i in range(1, 101):
            if freq[i] % 2 == 1:
                ans.append(i)
        return ans