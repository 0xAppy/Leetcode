class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows = len(board)
        cols = len(board[0])
        
        visited = [[0] * cols for _ in range(rows)]

        queue = deque()

        for r in range(rows):
            for c in range(cols):
                if r == 0 or r == rows-1 or c == 0 or c == cols-1:
                    if board[r][c] == 'O':
                        queue.append((r, c))
                        visited[r][c] = 1

        while len(queue) != 0:

            for _ in range(len(queue)):
                i, j = queue.popleft()

                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    new_i, new_j = i + dx, j + dy

                    if new_i < 0 or new_i >= rows or new_j < 0 or new_j >= cols: # out of index
                        continue 
                    
                    elif board[new_i][new_j] == 'X' or visited[new_i][new_j] == 1:
                        continue

                    else:
                        visited[new_i][new_j] = 1
                        queue.append((new_i, new_j))
        
        for r in range(rows):
            for c in range(cols):
                if visited[r][c] == 0:
                    board[r][c] = 'X'

        return board

#Optimal (Multi-source BFS)

#Start BFS from all boundary 'O' cells
#Mark them visited → these cannot be surrounded
#Explore 4 adjacent cells from each boundary 'O'
#Unvisited 'O' found? → mark visited and add to queue
#Boundary-connected 'O' cells remain unchanged
#Convert all unvisited cells to 'X'

#TC → O(rows × cols)
#SC → O(rows × cols)  (visited + queue)























