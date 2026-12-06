class Solution:
    def validArrangement(self, pairs):
        from collections import defaultdict
        grp = defaultdict(list)
        deg = defaultdict(int)
        for a, b in pairs:
            grp[a].append(b)
            deg[a] += 1
            deg[b] -= 1
        st = pairs[0][0]
        for x in deg:
            if deg[x] == 1:
                st = x
                break
        stack = [st]
        res = []
        while stack:
            x = stack[-1]
            if grp[x]:
                stack.append(grp[x].pop())
            else:
                res.append(stack.pop())
        res.reverse()
        return [[res[i], res[i+1]] for i in range(len(res)-1)]