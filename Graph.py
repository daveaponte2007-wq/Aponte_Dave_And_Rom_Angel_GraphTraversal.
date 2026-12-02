from collections import deque


class Graph:

    def __init__(self, V):
        self.V = V
        self.adj = []

        for i in range(V):
            self.adj.append([])

    def addEdge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)

    def neighbors(self, u):
        return self.adj[u]

    def printGraph(self):
        print("Adjacency List:")

        for i in range(self.V):
            print(i, "->", self.adj[i])

    def dfsFrom(self, start):
        visited = [False] * self.V

        print("Recursive DFS:", end=" ")
        self.dfsHelper(start, visited)
        print()

    def dfsHelper(self, u, visited):
        visited[u] = True
        print(u, end=" ")

        for v in self.neighbors(u):
            if not visited[v]:
                self.dfsHelper(v, visited)

    def iterativeDFS(self, start):
        visited = [False] * self.V
        stack = []

        stack.append(start)

        print("Iterative DFS:", end=" ")

        while stack:
            u = stack.pop()

            if visited[u]:
                continue

            visited[u] = True
            print(u, end=" ")

            for v in reversed(self.neighbors(u)):
                if not visited[v]:
                    stack.append(v)

        print()

    def bfs(self, start):
        visited = [False] * self.V
        distance = [-1] * self.V
        parent = [-1] * self.V

        queue = deque()

        visited[start] = True
        distance[start] = 0
        queue.append(start)

        print("BFS:", end=" ")

        while queue:
            u = queue.popleft()
            print(u, end=" ")

            for v in self.neighbors(u):
                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)

        print()
        print("Distances:", distance)
        print("Parents:", parent)

    def countComponents(self):
        visited = [False] * self.V
        count = 0

        for i in range(self.V):
            if not visited[i]:
                count += 1
                self.markVisited(i, visited)

        return count

    def markVisited(self, u, visited):
        visited[u] = True

        for v in self.neighbors(u):
            if not visited[v]:
                self.markVisited(v, visited)

    def isBipartite(self):
        color = [-1] * self.V

        for i in range(self.V):
            if color[i] == -1:
                queue = deque()
                queue.append(i)
                color[i] = 0

                while queue:
                    u = queue.popleft()

                    for v in self.neighbors(u):
                        if color[v] == -1:
                            color[v] = 1 - color[u]
                            queue.append(v)

                        elif color[v] == color[u]:
                            return False

        return True


graph = Graph(6)

graph.addEdge(0, 1)
graph.addEdge(0, 2)
graph.addEdge(1, 3)
graph.addEdge(1, 4)
graph.addEdge(2, 4)
graph.addEdge(3, 5)
graph.addEdge(4, 5)

graph.printGraph()

print()

graph.dfsFrom(0)
graph.iterativeDFS(0)
graph.bfs(0)

print()

print("Connected Components:", graph.countComponents())
print("Is Bipartite?", graph.isBipartite())