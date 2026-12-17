class Solution:
    def longestArithmetic(self, a):
        n = len(a)
        ans = 3
        l = 1
        m = 2
        e = 0
        for i in range(1, n - 1):
            j = i + 1
            r = 1
            if j <= n - 2:
                if e < j + 1:
                    e = j + 1
                    while e + 1 < n and a[e + 1] - a[e] == a[j + 1] - a[j]:
                        e += 1
                r = e - j + 1
                ans = max(ans, r + 1)
            x = a[j] - a[i - 1]
            if x % 2 == 0:
                d = x // 2
                left = l if i >= 2 and a[i - 1] - a[i - 2] == d else 1
                right = r if j + 1 < n and a[j + 1] - a[j] == d else 1
                ans = max(ans, left + 1 + right)
            l = m
            m = m + 1 if a[j] - a[i] == a[i] - a[i - 1] else 2
            ans = max(ans, m + 1)
        return min(ans, n)