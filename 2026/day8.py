from aocd import get_data, get_puzzle
from collections import defaultdict
from math import ceil, sqrt

def solve_part1():
    data = get_data(year=2026, day=8).splitlines()
    # data = get_puzzle(year=2026, day=8)._get_examples()[0].input_data.splitlines()
    # print(data)
    seed = data[0].split(":")[1].strip()
    start = int(data[1].split(":")[1].strip())
    length = int(data[2].split(":")[1].strip())
    password = seed
    step = 1
    while len(password) < start + length:
        password += password[step-1:step-1+step][::-1]
        step += 1
    # print(password)
    print("".join(password[start-1:start+length-1]))
    
def find_idx(seed_len, idx):
    while idx > seed_len:
        n = ceil((sqrt(8 * (idx - seed_len) + 1) - 1) / 2)
        s = n - ((n**2 + n) // 2 - idx + seed_len)
        idx = 2*n - s
        # print(n, s)
        # print(idx)
        
    return idx
    

def solve_part2():
    data = get_data(year=2026, day=8).splitlines()
    # data = get_puzzle(year=2026, day=8)._get_examples()[0].input_data.splitlines()
    seed = data[0].split(":")[1].strip()
    seed_len = len(seed)
    start = int(data[1].split(":")[1].strip())
    length = int(data[2].split(":")[1].strip())
    start += 100000000000000
    password = seed
    step = 1
    ans = [0] * length
    for i in range(length):
        idx = start + i 
        idx = find_idx(seed_len, idx)
        ans[i] = seed[idx-1]

    print("".join(ans))

solve_part1()
solve_part2()

# find_idx(5, 14)