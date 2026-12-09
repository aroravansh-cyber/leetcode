class Solution:
    def matchReplacement(self,s,sub,mappings):
        mp=set(map(tuple,mappings))
        n=len(sub)
        for i in range(len(s)-n+1):
            ok=True
            for j in range(n):
                if s[i+j]!=sub[j] and (sub[j],s[i+j]) not in mp:
                    ok=False
                    break
            if ok:
                return True
        return False