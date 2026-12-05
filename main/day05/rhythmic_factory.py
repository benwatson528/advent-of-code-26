import math


def solve(commands) -> int:
    tried_combinations = dict()
    distinct_answers = set()
    
    for c1 in commands:
        c1_display = process_command(c1, 0)
        distinct_answers.add(c1_display)
        tried_combinations[c1_display] = c1
        for c2 in commands:
            c2_display = process_command(c2, c1_display)
            distinct_answers.add(c2_display)
            tried_combinations[c2_display] = f"{c1} {c2}"
            for c3 in commands:
                c3_display = process_command(c3, c2_display)
                distinct_answers.add(c3_display)
                if f"{c1} {c2} {c3}" == "bksp oct *9":
                    print("here")
                tried_combinations[c3_display] = f"{c1} {c2} {c3}"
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
