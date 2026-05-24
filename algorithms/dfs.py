from structures.stack_ds import Stack


def dfs(graph, start):

    visited = set()

    stack = Stack()

    steps = []

    stack.push(start)

    while not stack.is_empty():

        current = stack.pop()

        if current not in visited:

            visited.add(current)

            steps.append({
                "type": "visit",
                "node": current,
                "visited": visited.copy()
            })

            for neighbor in reversed(graph[current]):

                if neighbor not in visited:
                    stack.push(neighbor)

    return steps