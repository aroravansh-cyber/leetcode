class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        l=len(s)
        lp=0
        rp=l-1
        while lp<=rp:
            if s[lp]==s[rp]:
                return lp
            else:
                lp+=1
                rp-=1
        return -1
