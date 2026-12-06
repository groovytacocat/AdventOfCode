from collections import deque, defaultdict


def bfs(start, graph):
    dist = {start: 0}
    frontier = deque([start])

    while frontier:
        cur = frontier.popleft()
        for neighbor in graph[cur]:
            if neighbor not in dist:
                dist[neighbor] = dist[cur] + 1
                frontier.append(neighbor)

    return dist


with open("input.txt", "r") as f:
    light_graph = defaultdict(set)
    for line in f:
        light, conns = line.split("-", 1)
        conns = conns.strip().split(",")
        light_graph[light].update(conns)
        for conn in conns:
            light_graph[conn].add(light)

    while len(light_graph) > 1:
        tbd = []
        for light, conns in list(light_graph.items()):
            if len(conns) < 4:
                tbd.append(light)
        for deletion in tbd:
            for conn in light_graph[deletion]:
                light_graph[conn].discard(deletion)
            light_graph.pop(deletion)
    print(f"Part 1: {list(light_graph)[0]}")
