def connected_components(graph):

    visited = set()

    components = []

    steps = []

    for node in graph:

        if node not in visited:

            component = []

            stack = [node]

            while stack:

                current = stack.pop()

                if current not in visited:

                    visited.add(current)

                    component.append(current)

                    steps.append({
                        "type": "visit",
                        "node": current,
                        "component": len(components) + 1,
                        "visited": visited.copy()
                    })

                    for neighbor in graph[current]:

                        if neighbor not in visited:
                            stack.append(neighbor)

            components.append(component)

    return components, steps