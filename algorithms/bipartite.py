from collections import deque


def is_bipartite(graph):

    color = {}

    steps = []

    for start in graph:

        if start not in color:

            queue = deque([start])

            color[start] = 0

            while queue:

                node = queue.popleft()

                steps.append({
                    "type": "visit",
                    "node": node,
                    "color": color[node],
                    "colors": color.copy()
                })

                for neighbor in graph[node]:

                    if neighbor not in color:

                        color[neighbor] = 1 - color[node]

                        queue.append(neighbor)

                    elif color[neighbor] == color[node]:

                        steps.append({
                            "type": "conflict",
                            "node1": node,
                            "node2": neighbor
                        })

                        return False, steps

    return True, steps