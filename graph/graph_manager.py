from collections import deque


class GraphManager:
    def __init__(self):
        self.graph = {}

    def add_node(self, node):
        if node not in self.graph:
            self.graph[node] = []

    def add_edge(self, u, v):
        self.add_node(u)
        self.add_node(v)

        self.graph[u].append(v)
        self.graph[v].append(u)

    def clear(self):
        self.graph = {}

    def bfs(self, start):
        visited = set()
        queue = deque([start])

        visited.add(start)

        order = []
        levels = {start: 0}

        while queue:
            node = queue.popleft()
            order.append(node)

            for neigh in self.graph[node]:
                if neigh not in visited:
                    visited.add(neigh)
                    queue.append(neigh)
                    levels[neigh] = levels[node] + 1

        return order, levels

    def dfs(self, start):
        visited = set()
        order = []

        disc = {}
        finish = {}

        time = [0]

        def dfs_visit(node):
            visited.add(node)

            time[0] += 1
            disc[node] = time[0]

            order.append(node)

            for neigh in self.graph[node]:
                if neigh not in visited:
                    dfs_visit(neigh)

            time[0] += 1
            finish[node] = time[0]

        dfs_visit(start)

        return order, disc, finish

    def adjacency_matrix(self):
        nodes = list(self.graph.keys())

        matrix = []

        for u in nodes:
            row = []
            for v in nodes:
                if v in self.graph[u]:
                    row.append(1)
                else:
                    row.append(0)
            matrix.append(row)

        return nodes, matrix

    def adjacency_list_text(self):
        text = ""

        for node in self.graph:
            text += f"{node} -> "
            text += ", ".join(self.graph[node])
            text += "\n"

        return text