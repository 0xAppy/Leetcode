class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        if image[sr][sc] == color:
            return image

        rows = len(image)
        cols = len(image[0])
        image_copy = deepcopy(image)

        queue = deque()
        image_copy[sr][sc] = color
        queue.append((sr, sc))

        while len(queue) != 0:

            n = len(queue)

            for _ in range(n):
                i, j = queue.popleft()

                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    new_i, new_j = i + dx, j + dy

                    if new_i < 0 or new_i == rows or new_j < 0 or  new_j == cols: # out of index
                        continue
                    if image_copy[new_i][new_j] != image[sr][sc]:
                        continue

                    image_copy[new_i][new_j] = color
                    queue.append((new_i, new_j))

        return image_copy






        