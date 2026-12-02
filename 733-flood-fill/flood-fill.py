class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        # edge case
        if image[sr][sc] == color:
            return image

        rows = len(image)
        cols = len(image[0])

        visited = [0] * (rows * cols)
        original_color = image[sr][sc]
        image[sr][sc] = color

        def backttracking(image, visited, sr, sc):

            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                new_i, new_j = sr + dx, sc + dy

                if new_i < 0 or new_i == rows or new_j < 0 or new_j == cols:
                    continue

                if image[new_i][new_j] != original_color:
                    continue

                image[new_i][new_j] = color
                backttracking(image, visited, new_i, new_j)

        backttracking(image, visited, sr, sc)
        return image

#Optimal (DFS / Recursion)

#Already same color? → no changes needed
#Store original color to identify connected cells
#Explore all 4 adjacent directions
#Matching color found? → recolor immediately
#Recurse to explore its connected neighbors
#Continue until the entire connected region is filled

#TC → O(rows × cols)
#SC → O(rows × cols)  (recursion stack)


        