def solve(seed, start, length) -> str:
    password = seed
    n = 1
    while len(password) < start+length:
        password = password + password[n-1:n+n-1][::-1]
        n += 1
    return password[start-1:start+length-1]
