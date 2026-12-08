from math import isqrt


def solve_p1(seed, start, length) -> str:
    password = seed
    n = 1
    while len(password) < start+length:
        password = password + password[n-1:n+n-1][::-1]
        n += 1
    return password[start-1:start+length-1]


def solve_p2(seed, start, length) -> str:
    return "".join(letter_at(seed, p) for p in range(start, start + length))


def letter_at(seed, position) -> str:
    seed_length = len(seed)
    while position > seed_length:
        letters_added = position - seed_length
        step = (isqrt(8 * letters_added + 1) - 1) // 2
        step += 1 if step * (step + 1) // 2 < letters_added else 0
        end_of_step = seed_length + step * (step + 1) // 2
        position = end_of_step + step - position
    return seed[position - 1]
