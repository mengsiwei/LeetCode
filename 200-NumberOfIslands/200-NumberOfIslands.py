# Last updated: 12/29/2026, 2:26:20 PM
class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        count = 0
        row, col = len(grid), len(grid[0])

        for i in range(row):
            for j in range(col):
                if grid[i][j] == "1":
                    self.dfs(grid, row, col, i, j)
                    count += 1
        
        return count
    
    def dfs(self, grid, row, col, i, j):
        if i<0 or i>=row or j<0 or j>=col or grid[i][j]=='0':
            return 
        
        grid[i][j] = '0'
        self.dfs(grid, row, col, i-1, j)
        self.dfs(grid, row, col, i+1, j)
        self.dfs(grid, row, col, i, j-1)
        self.dfs(grid, row, col, i, j+1)
        # count = 0
        # row, col = len(grid), len(grid[0])       
        # for i in range(0, row):
        #     for j in range(0, col):
        #         if grid[i][j] == '1':
        #             dfs(grid, i, j, row, col)
        #             count += 1
        # return count
    
# def dfs(grid, i, j, row, col):
#     if i<0 or i>=row or j<0 or j>=col or grid[i][j]=='0':
#         return

#     grid[i][j] = '0'

#     dfs(grid, i+1, j, row, col)
#     dfs(grid, i, j+1, row, col)
#     dfs(grid, i-1, j, row, col)
#     dfs(grid, i, j-1, row, col)

    

