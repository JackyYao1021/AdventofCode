from aocd import get_data
from collections import Counter
data = get_data(year=2026, day=2)

MAP = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def solve_part1():
    lines = data.splitlines()[0]
    lines = "r" + lines
    n = len(lines)
    idx = 0
    ans = 0
    while idx < n-1:
        ans += ((MAP[lines[idx+1]] - MAP[lines[idx]]) % 6) if (MAP[lines[idx+1]] - MAP[lines[idx]]) % 6 != 0 else 6 
        idx += 1
    print(ans)
        
    

def solve_part2():
    lines = data.splitlines()[0]
    lines = "r" + lines
    counter = Counter(lines)
    seq = "rvbgyo"
    ans = 0
    for c in seq:
        ans += ((counter[c] - 1) * 6) if counter[c] > 0 else 0
    prev = "r"
    for c in seq:
        if counter[c] > 0:
            ans += (MAP[c] - MAP[prev]) % 6
            prev = c
    print(ans)
    

solve_part1()
solve_part2()