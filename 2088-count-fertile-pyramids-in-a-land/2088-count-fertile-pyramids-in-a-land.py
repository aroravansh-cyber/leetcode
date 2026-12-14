class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        rows,cols=len(grid),len(grid[0])
        def solve(order):
            ans=0
            for idx in range(1,rows):
                curr,last=order[idx],order[idx - 1]
                for c in range(1,cols-1):
                    if grid[curr][c]:
                        grid[curr][c]=1+min(grid[last][c-1],grid[last][c], grid[last][c+1])
                        ans+=grid[curr][c]-1
            for line in grid:
                for c in range(cols):
                    if line[c]:
                        line[c]=1
            return ans
        return solve(range(rows-1,-1,-1)) + solve(range(rows))