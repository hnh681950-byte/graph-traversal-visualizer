def detect_cycle(graph):

    visited = set()

    steps = []

    def dfs(node, parent):

        visited.add(node)

        steps.append({
            "type": "visit",
            "node": node,
            "visited": visited.copy()
        })

        for neighbor in graph[node]:

            if neighbor not in visited:

                if dfs(neighbor, node):
                    return True

            elif neighbor != parent:

                steps.append({
                    "type": "cycle",
                    "from": node,
                    "to": neighbor
                })

                return True

        return False

    for node in graph:

        if node not in visited:

            if dfs(node, None):
                return True, steps

    return False, steps