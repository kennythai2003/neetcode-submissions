class Graph:
    
    def __init__(self):
        self.adjList = {}

    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adjList:
            self.adjList[src] = []
        if dst not in self.adjList:
            self.adjList[dst] = []
        self.adjList[src].append(dst)


    def removeEdge(self, src: int, dst: int) -> bool:
        if src not in self.adjList or dst not in self.adjList:
            return False
        else:
            self.adjList[src].remove(dst)
            return True

    def hasPath(self, src: int, dst: int) -> bool:
        queue = deque()
        visited = set()
        queue.append(src)
        visited.add(src)

        while queue:
            for i in range(len(queue)):
                cur = queue.popleft()
                if cur == dst:
                    return True
            
                for neighbor in self.adjList[cur]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)
        return False









