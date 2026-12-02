
class Solution:
    def smallestStringWithSwaps(self,s,pairs):
        from collections import defaultdict
        p=list(range(len(s)))
        def find(x):
            if p[x]!=x:
                p[x]=find(p[x])
            return p[x]
        for x,y in pairs:
            p[find(x)]=find(y)
        d=defaultdict(list)
        for i in range(len(s)):
            d[find(i)].append(s[i])
        for v in d.values():
            v.sort(reverse=True)
        ans=[]
        for i in range(len(s)):
            ans.append(d[find(i)].pop())
        return "".join(ans)
