class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        if not heights or not heights[0]:
            return []
        rows, cols = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()
        def dfs(r: int, c: int, visited: set, prev_height: int) -> None:
            if (
                (r, c) in visited
                or r < 0 or r >= rows
                or c < 0 or c >= cols
                or heights[r][c] < prev_height
            ):
                return
            visited.add((r, c))
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                dfs(r + dr, c + dc, visited, heights[r][c])
        for c in range(cols):
            dfs(0, c, pacific, heights[0][c])
            dfs(rows - 1, c, atlantic, heights[rows - 1][c])
        for r in range(rows):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, cols - 1, atlantic, heights[r][cols - 1])
        return [[r, c] for r, c in pacific & atlantic]

#notes: I leaned too heavily on AI for this solution because I couldn't think of an efficient algorithm. I need to work on problem solving and learn DFS and BFS.
#master of concepts: 3/10