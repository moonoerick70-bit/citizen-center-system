class ReferralGraph:
    """Adjacency-list graph. BFS and DFS are implemented explicitly."""
    def __init__(self):
        self.graph = {
            "Reception": ["Document Verification"],
            "Document Verification": ["Payment", "National Registration"],
            "Payment": ["Approval"],
            "Approval": ["Collection"],
            "National Registration": ["Collection"],
            "Collection": []
        }

    def add_vertex(self, department):
        if department not in self.graph:
            self.graph[department] = []
            return True
        return False

    def add_edge(self, department1, department2):
        if department1 not in self.graph or department2 not in self.graph:
            return False
        if department2 not in self.graph[department1]:
            self.graph[department1].append(department2)
        return True

    def bfs(self, start, target):
        if start not in self.graph or target not in self.graph:
            return []
        visited = {start}
        queue = [(start, [start])]
        front = 0
        while front < len(queue):
            vertex, path = queue[front]
            front += 1
            if vertex == target:
                return path
            for neighbour in self.graph[vertex]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append((neighbour, path + [neighbour]))
        return []

    def dfs(self, start, target):
        if start not in self.graph or target not in self.graph:
            return []
        visited = set()
        path = []
        def visit(vertex):
            visited.add(vertex)
            path.append(vertex)
            if vertex == target:
                return True
            for neighbour in self.graph[vertex]:
                if neighbour not in visited and visit(neighbour):
                    return True
            path.pop()
            return False
        return path[:] if visit(start) else []
