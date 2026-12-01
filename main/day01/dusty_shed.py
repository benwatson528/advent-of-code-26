import math


def solve(c, is_most_common) -> int:
    return math.prod([x for x in sorted(c, key=c.get, reverse=is_most_common)][:3])
