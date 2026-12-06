from collections import deque


def solve_p1(lights) -> int:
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


def solve_p2(lights, known_coords, coord_to_find):
    add_missing_keys(lights)
    # how far away relatively is 2026 from 1?
    known_distances = {}
    for k, _ in known_coords.items():
        known_distances[k] = distance_to_node(k, coord_to_find, lights)

    answers = []
    for x in range(100):
        for y in range(100):
            if check_coord(known_distances, known_coords, x, y):
                answers.append((x, y))
    return answers


def check_coord(known_distances, known_coords, x, y) -> bool:
    for k, v in known_distances.items():
        coords = known_coords[k]
        manhattan_dist = manhattan_distance(x, y, coords[0], coords[1])
        if manhattan_dist != v:
            return False
    return True


def manhattan_distance(x1, y1, x2, y2):
    return abs(x1 - x2) + abs(y1 - y2)


def distance_to_node(start_id, id_to_find, lights):
    shortest_distance = 9999
    visited = set()
    queue = deque([(start_id, 0)])

    while queue:
        node, dist = queue.popleft()
        if node not in visited:
            visited.add(node)
            if node == id_to_find:
                shortest_distance = min(shortest_distance, dist)
            else:
                for neighbour in lights[node]:
                    if neighbour not in visited:
                        queue.append((neighbour, dist + 1))
    return shortest_distance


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
    for k, v in list(lights.items()):
        for c in v:
            lights.setdefault(c, [])
            if k not in lights[c]:
                lights[c].append(k)
