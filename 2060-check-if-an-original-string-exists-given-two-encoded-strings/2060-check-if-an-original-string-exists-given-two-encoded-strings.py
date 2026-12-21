from functools import cache
class Solution:
    def possiblyEquals(self,s1:str,s2:str)->bool:
        m,n=len(s1),len(s2)
        @cache
        def dfs(i,j,d):
            if i==m and j==n:
                return d==0
            if i<m and s1[i].isdigit():
                num=0
                for k in range(i,m):
                    if not s1[k].isdigit():
                        break
                    num=num*10+int(s1[k])
                    if dfs(k+1,j,d+num):
                        return True
                return False
            if j<n and s2[j].isdigit():
                num=0
                for k in range(j,n):
                    if not s2[k].isdigit():
                        break
                    num=num*10+int(s2[k])
                    if dfs(i,k+1,d-num):
                        return True
                return False
            if d>0:
                return j<n and dfs(i,j+1,d-1)
            if d<0:
                return i<m and dfs(i+1,j,d+1)
            return i<m and j<n and s1[i]==s2[j] and dfs(i+1,j+1,0)
        return dfs(0,0,0)