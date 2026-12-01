class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(i, j):
            grid[i][j]='-1'

            dirs=[[-1, 0], [1, 0], [0, 1], [0, -1]]
            for _dir in dirs:
                x, y = i+_dir[0], j+_dir[1]
                if x>=0 and y>=0 and x<len(grid) and y<len(grid[i]) and grid[x][y]=='1':
                    dfs(x, y)

        result = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == '1':
                    dfs(i, j)
                    result+=1
        
        return result