class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])

        visited = [[0] * cols for _ in range(rows)]

        queue = deque()

        one_count = sum(row.count(1) for row in grid)
        
        for r in range(rows):
            for c in range(cols):
                if r == 0 or r == rows-1 or c == 0 or c == cols-1: # iterating boundary only!
                    if grid[r][c] == 1:
                        queue.append((r, c))
                        visited[r][c] = 1 
                        one_count -= 1
        print(queue)

        while len(queue) != 0:
            
            for _ in range(len(queue)):
                i, j = queue.popleft()

                for dx, dy in [(1, 0), (-1, 0), (0, -1), (0, 1)]:
                    new_i, new_j = i+dx, j+dy

                    if new_i < 0 or new_i >= rows or new_j < 0 or new_j >= cols: # out of index 
                        continue
                    
                    elif grid[new_i][new_j] == 0:
                        continue
                    
                    else:
                        if visited[new_i][new_j] == 1:
                            continue
                        visited[new_i][new_j] = 1
                        queue.append((new_i, new_j))
                        one_count -= 1
        
        return one_count

#Optimal (Multi-source BFS)

#Count all land cells initially
#Add all boundary land cells (1) to the queue
#Mark them visited and subtract them from the count
#BFS explores all 4 adjacent directions
#Unvisited land found? → mark visited, enqueue and decrement count
#Remaining land cells → cannot reach the boundary, so they are enclaves

#TC → O(rows × cols)
#SC → O(rows × cols)  (visited + queue)
















        

