from structures.queue_ds import Queue


def bfs(graph, start):

    visited = set()

    queue = Queue()

    steps = []

    queue.enqueue(start)

    visited.add(start)

    while not queue.is_empty():

        current = queue.dequeue()

        steps.append({
            "type": "visit",
            "node": current,
            "visited": visited.copy()
        })

        for neighbor in graph[current]:

            if neighbor not in visited:

                visited.add(neighbor)

                queue.enqueue(neighbor)

    return steps