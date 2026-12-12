PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
MISSING_PIECES = {"UD": "|", "UL": "J", "UR": "L", "DL": "7", "DR": "F", "LR": "-"}


def solve(traces) -> int:
    print_grid(traces)
    while True:
        if not add_trace(traces):
            return score(traces)


def add_trace(traces):
    for (x, y), t in traces.items():
        if t == ".":
            # what if we just look at what sides it can connect to
            # then we know which piece to put in
            # e.g. if we know it can connect above and right we can place it

            adjacent = ""
            maybe = ""
            blocked = ""
            above = traces.get((x, y - 1), " ")
            if above in "|F7":
                adjacent += "U"
            elif above == ".":
                maybe += "U"
            else:
                blocked += "U"

            down = traces.get((x, y - 1), " ")
            if down in "|LJ":
                adjacent += "D"
            elif down == ".":
                maybe += "D"
            else:
                blocked += "D"

            left = traces.get((x - 1, y), " ")
            if left in "-FL":
                adjacent += "L"
            elif left == ".":
                maybe += "L"
            else:
                blocked += "L"

            right = traces.get((x - 1, y), " ")
            if right in "-7J":
                adjacent += "R"
            elif right == ".":
                maybe += "R"
            else:
                blocked += "R"

            if len(adjacent) == 2:
                traces[(x, y)] = MISSING_PIECES[adjacent]
                print(f"({x}, {y}) = {MISSING_PIECES[adjacent]}")
                print_grid(traces)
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
