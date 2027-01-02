class Solution:
    def secondHighest(self, s: str) -> int:
        x=set()
        for i in s:
            if i.isdigit():
                x.add(int(i))
        x=sorted(x,reverse=True)
        if len(x)>=2:
            return x[1]
        else:
            return -1
