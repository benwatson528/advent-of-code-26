WAYPOINTS = "roygbv"


def solve(instructions, choose_longest_next=False) -> int:
    current_idx = 0
    num_steps = 0
    while instructions:
        if choose_longest_next:
            destination = max(instructions, key=lambda x: get_distance(current_idx, WAYPOINTS.index(x)))
            instructions = instructions.replace(destination, '', 1)
        else:
            destination = instructions[0]
            instructions = instructions[1:]

        next_idx = WAYPOINTS.index(destination)
        num_steps += get_distance(current_idx, next_idx)
        current_idx = next_idx
    return num_steps


def get_distance(current_idx, next_idx):
    if next_idx < current_idx:
        return (len(WAYPOINTS) - current_idx) + next_idx
    elif next_idx == current_idx:
        return len(WAYPOINTS)
    else:
        return next_idx - current_idx
