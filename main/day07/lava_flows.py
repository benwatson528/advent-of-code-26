from z3 import Real, Solver


def solve_p1(known_coords, between, relative, target):
    while target not in known_coords:
        for name, (p1, p2) in between:
            if name not in known_coords and p1 in known_coords and p2 in known_coords:
                p1x, p1y = known_coords[p1]
                p2x, p2y = known_coords[p2]
                known_coords[name] = (p1x + p2x) // 2, (p1y + p2y) // 2
                break

        for name, (dx, dy, p1) in relative:
            if name not in known_coords and p1 in known_coords:
                p1x, p1y = known_coords[p1]
                known_coords[name] = p1x + dx, p1y + dy
                break

    return known_coords[target]


def solve_p2(known_coords, between, relative, target):
    solver = Solver()
    all_words = {}
    equations = []
    for name, (x, y) in known_coords.items():
        all_words[f"{name}_x"] = Real(f"{name}_x")
        all_words[f"{name}_y"] = Real(f"{name}_y")
        equations.append(f"{name}_x == {x}")
        equations.append(f"{name}_y == {y}")

    for name, (p1, p2) in between:
        for n in (name, p1, p2):
            all_words[f"{n}_x"] = Real(f"{n}_x")
            all_words[f"{n}_y"] = Real(f"{n}_y")
        equations.append(f"2 * {name}_x == ({p1}_x + {p2}_x)")
        equations.append(f"2 * {name}_y == ({p1}_y + {p2}_y)")

    for name, (dx, dy, p1) in relative:
        for n in (name, p1):
            all_words[f"{n}_x"] = Real(f"{n}_x")
            all_words[f"{n}_y"] = Real(f"{n}_y")
        equations.append(f"{name}_x == {p1}_x + {dx}")
        equations.append(f"{name}_y == {p1}_y + {dy}")

    for equation in equations:
        solver.add(eval(equation, {}, all_words))
    solver.check()
    model = solver.model()
    return model.eval(all_words[f"{target}_x"]).as_long(), model.eval(all_words[f"{target}_y"]).as_long()
