from aocd import get_data
data = get_data(year=2026, day=4)
def check(line, k):
    for i in range(k):
        prev = line[i]
        for j in range(i, len(line), k):
            if line[j] == "?":
                continue
            elif line[j] != prev and prev == "?":
                prev = line[j]
            elif line[j] != prev and prev != "?":
                return False
    return True


def solve_part1():
    ans = 0
    for line in data.splitlines():
        for i in range(1, len(line)+1):
            if check(line, i):
                ans += i
                break
    print(ans)
    
def solve_part2():
    line = map(str.strip, data.splitlines())
    line = "".join(line)
    for i in range(1, len(line)+1):
        if check(line, i):
            print(i)
            break

solve_part1()
solve_part2()