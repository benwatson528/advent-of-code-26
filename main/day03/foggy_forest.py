def solve(trees) -> int:
    num_squares = 0
    for (tx, ty) in trees:
        for below in (t for t in trees if t[0] == tx and t[1] > ty):
            num_squares += ((tx + (below[1] - ty), ty) in trees and (below[0] + (below[1] - ty), below[1]) in trees)
    return num_squares


def solve_rotated(trees) -> int:
    num_squares = 0
    for (tx, ty) in trees:
        for bottom_left in (t for t in trees if t[0] <= tx and t[1] > ty and t != (tx, ty)):
            delta = bottom_left[0] - tx, bottom_left[1] - ty
            if (tx + delta[1], ty - delta[0]) in trees:
                if (bottom_left[0] + delta[1], bottom_left[1] - delta[0]) in trees:
                    num_squares += 1
    return num_squares
