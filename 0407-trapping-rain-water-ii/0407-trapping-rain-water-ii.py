import heapq

class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:

        if not heightMap or not heightMap[0]:
            return 0

        rows = len(heightMap)
        cols = len(heightMap[0])

        visited = [[False] * cols for _ in range(rows)]
        heap = []

        for i in range(rows):
            for j in range(cols):
                if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
                    heapq.heappush(heap, (heightMap[i][j], i, j))
                    visited[i][j] = True

        water = 0

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while heap:

            height, r, c = heapq.heappop(heap)

            for dr, dc in directions:

                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:

                    visited[nr][nc] = True

                    if heightMap[nr][nc] < height:
                        water += height - heightMap[nr][nc]

                    new_height = max(height, heightMap[nr][nc])

                    heapq.heappush(heap, (new_height, nr, nc))

        return water