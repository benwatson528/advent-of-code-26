def solve_p1(buttons) -> int:
    distinct_answers = {0}
    distinct_answers.update(process_command(b, s)
                            for _ in range(3)
                            for s in frozenset(distinct_answers)
                            for b in buttons)
    return sum(distinct_answers)


def solve_p2(buttons) -> int:
    distinct_answers = set()
    new_paths = {0}
    while new_paths:
        s = new_paths.pop()
        for b in buttons:
            display = process_command(b, s)
            if display <= 9999 and display not in distinct_answers:
                distinct_answers.add(display)
                new_paths.add(display)
    return sum(distinct_answers)


def process_command(command, display):
    if command == "bksp":
        else_ = int(str(display)[:-1]) if display > 9 else 0
        return else_
    elif command == "oct":
        return int(oct(display)[2:])
    elif "->" in command:
        return int(str(display).replace(command[0], command[3]))
    elif "/" in command:
        return display // int(command[1])
    elif "*" in command:
        return display * int(command[1])
    else:
        return int(str(display) + command)
