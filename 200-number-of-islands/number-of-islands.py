class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        rows = len(grid)
        cols = len(grid[0])

        land = 0

        visited = [[0] * cols for _ in range(rows)]

        queue = deque()

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == "1" and visited[r][c] == 0:

                    queue.append((r, c))
                    land += 1
                    visited[r][c] = 1
        
                    while len(queue) != 0:
            
                        i, j = queue.popleft()
                 
                        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
                            new_i, new_j = i+dx, j+dy

                            if new_i < 0 or new_i >= rows or new_j < 0 or new_j >= cols: # out of index
                                continue

                            if grid[new_i][new_j] == "1" and visited[new_i][new_j] == 0: 
                                visited[new_i][new_j] = 1
                                queue.append((new_i, new_j))

        return land
                    
#Optimal (BFS)

#Traverse every cell in the grid
#Unvisited land ('1') found? → increment island count
#Start BFS from that cell to explore the entire island
#Check all 4 adjacent directions
#Unvisited land found? → mark visited and add to queue
#Continue until the entire island is explored
#Repeat until all cells are processed

#TC → O(rows × cols)
#SC → O(rows × cols)  (visited + queue)
                         
