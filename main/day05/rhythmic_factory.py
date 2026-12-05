def solve(buttons) -> int:
    distinct_answers = set()

    for c1 in buttons:
        c1_display = process_command(c1, 0)
        distinct_answers.add(c1_display)
        for c2 in buttons:
            c2_display = process_command(c2, c1_display)
            distinct_answers.add(c2_display)
            for c3 in buttons:
                c3_display = process_command(c3, c2_display)
                distinct_answers.add(c3_display)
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
