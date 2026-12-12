PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
MISSING_PIECES = {"UD": "|", "UL": "J", "UR": "L", "DL": "7", "DR": "F", "LR": "-",
                  "DU": "|", "LU": "J", "RU": "L", "LD": "7", "RD": "F", "RL": "-"}
# "if I'm looking up then I can connect to |F7"
VALID_CONNECTORS = {"U": "|F7", "D": "|LJ", "L": "-FL", "R": "-7J"}
DIRECTIONS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


def solve_p1(traces) -> int:
    # print_grid(traces)
    while True:
        if not add_trace(traces):
            return score(traces)


def solve_p2(traces) -> int:
    # print_grid(traces)
    while True:
        if not add_trace(traces):
            return score(traces)


def add_trace(traces):
    for (x, y), t in traces.items():
        if t == ".":
            adjacent = ""
            blocked = ""

            for direction, (dx, dy) in DIRECTIONS.items():
                connected = traces.get((x + dx, y + dy), " ")
                if connected in VALID_CONNECTORS[direction]:
                    adjacent += direction
                elif connected != ".":
                    blocked += direction

            if len(adjacent) == 2:
                traces[(x, y)] = MISSING_PIECES[adjacent]
                # print(f"({x}, {y}) = {MISSING_PIECES[adjacent]}")
                # print_grid(traces)
                return True
            elif len(blocked) == 2:
                # we need to add the not blocked, not adjacent...
                diff = "".join(set(list("UDLR")) - set(list(blocked)))
                traces[(x, y)] = MISSING_PIECES[diff]
                # print(f"({x}, {y}) = {MISSING_PIECES[diff]}")
                # print_grid(traces)
                return True
    return False


def score(traces):
    total_score = 0
    for (x, y), t in traces.items():
        total_score += (PRINT_TIMES.get(t, 0) * (y + 1 + (x * 1000)))
    return total_score


def print_grid(traces):
    max_x, max_y = max(x for (x, _) in traces.keys()), max(y for (_, y) in traces.keys())
    for y in range(max_y + 1):
        for x in range(max_x + 1):
            print(traces[(x, y)], end="")
        print()
    print()
    print()
