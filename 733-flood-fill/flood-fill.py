class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        if image[sr][sc] == color:
            return image

        rows = len(image)
        cols = len(image[0])

        queue = deque()
        original_color = image[sr][sc]

        image[sr][sc] = color
        queue.append((sr, sc))

        while len(queue) != 0:

            n = len(queue)

            for _ in range(n):
                i, j = queue.popleft()

                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    new_i, new_j = i + dx, j + dy

                    if new_i < 0 or new_i == rows or new_j < 0 or new_j == cols:
                        continue

                    if image[new_i][new_j] != original_color:
                        continue

                    image[new_i][new_j] = color
                    queue.append((new_i, new_j))

        return image

#Optimal (BFS)

#Already same color? → no changes needed
#Store original color to identify connected cells
#Change starting cell first → prevents revisiting
#Queue processes cells level by level
#Check 4 adjacent cells for the original color
#Matching cell? → recolor and add to queue
#Continue until all connected cells are filled

#TC → O(rows × cols)
#SC → O(rows × cols)  (queue)