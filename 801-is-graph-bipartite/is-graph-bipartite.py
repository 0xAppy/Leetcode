class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:

        visited = [-1] * len(graph)
        queue = deque()

        for g in range(len(graph)):
            
            if visited[g] == -1:
                queue.append(g)
                visited[g] = 1

            while len(queue) != 0:
                node = queue.popleft()

                for i in graph[node]:
        
                    if visited[i] == -1:
                        if visited[node] == 1:
                            visited[i] = 0
                        else:
                            visited[i] = 1
                        
                        queue.append(i)

                    else:
                        if visited[node] == visited[i]:
                            return False
                        
        return True

#Optimal (BFS + Graph Coloring)

#Initialize all nodes as uncolored (-1)
#Start BFS from every unvisited component
#Assign starting node color 1
#Visit all adjacent neighbors
#Uncolored neighbor? → assign opposite color and enqueue
#Already colored with same color? → not bipartite
#If all components are colored without conflict → True

#TC → O(V + E)
#SC → O(V)  (visited/color array + queue)



     