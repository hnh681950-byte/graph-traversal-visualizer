def classify_edges(graph):

    visited = set()

    discovery = {}

    finish = {}

    parent = {}

    edge_types = []

    time = [0]

    steps = []

    def dfs(node):

        visited.add(node)

        time[0] += 1

        discovery[node] = time[0]

        steps.append({
            "type": "discover",
            "node": node,
            "time": discovery[node]
        })

        for neighbor in graph[node]:

            if neighbor not in visited:

                parent[neighbor] = node

                edge_types.append(
                    (node, neighbor, "Tree Edge")
                )

                dfs(neighbor)

            elif neighbor not in finish:

                edge_types.append(
                    (node, neighbor, "Back Edge")
                )

            elif discovery[node] < discovery[neighbor]:

                edge_types.append(
                    (node, neighbor, "Forward Edge")
                )

            else:

                edge_types.append(
                    (node, neighbor, "Cross Edge")
                )

        time[0] += 1

        finish[node] = time[0]

        steps.append({
            "type": "finish",
            "node": node,
            "time": finish[node]
        })

    for node in graph:

        if node not in visited:

            dfs(node)

    return edge_types, steps