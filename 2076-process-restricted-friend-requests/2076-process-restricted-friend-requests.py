class Solution:
    def friendRequests(self, n, restrictions, requests):
        p = list(range(n))
        def f(x):
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x
        res = []
        for u, v in requests:
            a, b = f(u), f(v)
            ok = True
            if a != b:
                for x, y in restrictions:
                    s = {f(x), f(y)}
                    if s == {a, b}:
                        ok = False
                        break
                if ok:
                    p[a] = b
            res.append(ok)
        return res