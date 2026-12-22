class Solution:
    def numIslands(self, grid):
        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])
        result = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] != "1":
                    continue
                result += 1
                grid[i][j] = "0"
                stack = [(i, j)]
                while stack:
                    x, y = stack.pop()
                    for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                        if 0 <= a < rows and 0 <= b < cols and grid[a][b] == "1":
                            grid[a][b] = "0"
                            stack.append((a, b))
        return result
