def solve(known_coords, between, relative, target):
    while target not in known_coords:
        for name, (p1, p2) in between.items():
            if name not in known_coords and p1 in known_coords and p2 in known_coords:
                p1x, p1y = known_coords[p1]
                p2x, p2y = known_coords[p2]
                known_coords[name] = (p1x + p2x) // 2, (p1y + p2y) // 2
                break

        for name, (dx, dy, p1) in relative.items():
            if name not in known_coords and p1 in known_coords:
                p1x, p1y = known_coords[p1]
                known_coords[name] = p1x + dx, p1y + dy
                break

    return known_coords[target]
