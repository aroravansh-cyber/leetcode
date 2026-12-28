class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        lit = [False] * n
        for order in (range(n), range(n-1,-1,-1)):
            power = -1
            for i in order:
                power = max(power - 1, lights[i] or -1)
                if power >= 0:
                    lit[i] = True
        count = i = 0
        while i < n:
            if lit[i]:
                i += 1
            else:
                count += 1
                i += 3
        return count