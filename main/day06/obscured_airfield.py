from collections import defaultdict, deque


def solve(lights) -> int:
    add_missing_keys(lights)
    longest_distance = 0
    longest_node = 0
    for l, c in lights.items():
        if len(c) == 4:
            dist = distance_to_edge(l, lights)
            if dist > longest_distance:
                longest_node = l
                longest_distance = dist
    return longest_node


def distance_to_edge(l, lights):
    shortest_distance = 9999
    visited = set()
    queue = deque([(l, 0)])

    while queue:
        node, dist = queue.popleft()
        if node not in visited:
            visited.add(node)
            if len(lights[node]) < 4:
                shortest_distance = min(shortest_distance, dist + 1)
            else:
                for neighbour in lights[node]:
                    if neighbour not in visited:
                        queue.append((neighbour, dist + 1))
    return shortest_distance


def add_missing_keys(lights):
    missing_keys = defaultdict()
    for k, v in lights.items():
        for c in v:
            if c not in lights.keys():
                missing_keys[c] = [k]

    for k, v in missing_keys.items():
        lights[k] = v

    for l in lights:
        for k, v in lights.items():
            if l in v and k not in lights[l]:
                lights[l].append(k)
