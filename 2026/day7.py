from aocd import get_data, get_puzzle
from collections import defaultdict
data = get_data(year=2026, day=7)
print(get_puzzle(year=2026, day=7).input_data_path)
# data = """A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B
# """
pos = defaultdict(list)
between = defaultdict(list)
away = defaultdict(list)

def dfs(i):
    if i in pos:
        return pos[i]
    elif i in between:
        a, b = between[i]
        x1, y1 = dfs(a)
        x2, y2 = dfs(b)
        pos[i] = ((x1+x2)//2, (y1+y2)//2)
        return pos[i]
    elif i in away:
        a, (dx, dy) = away[i]
        x, y = dfs(a)
        pos[i] = (x+dx, y+dy)
        return pos[i]


def solve_part1(target):
    for line in data.splitlines():
        arr = line.split(" ")
        if arr[2] == "at":
            pos[arr[0]] = (int(arr[3].split(",")[0]), int(arr[3].split(",")[1]))
        elif arr[2] == "between":
            between[arr[0]] = (arr[3], arr[5])
        elif arr[3] == "from":
            away[arr[0]] = (arr[4], (int(arr[2].split(",")[0]), int(arr[2].split(",")[1])))
        else:
            print("Unknown line", line)
            
    print(dfs(target)) 
    
def solve_part2(target):
    relative_pos = defaultdict(list)
    for line in data.splitlines():
        arr = line.split(" ")
        if arr[2] == "at":
            pos[arr[0]] = (int(arr[3].split(",")[0]), int(arr[3].split(",")[1]))
        elif arr[2] == "between":
            a, b, c = arr[0], arr[3], arr[5]
            between[arr[0]] = (arr[3], arr[5])
            # b, a, c
            relative_pos[a].append((1, b, c)) # middle
            relative_pos[b].append((2, a, c)) # one side (op, middle, other side)
            relative_pos[c].append((2, a, b))
        elif arr[3] == "from":
            a, b = arr[0], arr[4]
            dx, dy = int(arr[2].split(",")[0]), int(arr[2].split(",")[1])
            relative_pos[a].append((3, b, (dx, dy)))
            relative_pos[b].append((3, a, (-dx, -dy)))
    visiting = set()
    def dfs2(i):
        if i in pos:
            return pos[i]
        if i in visiting:
            return None
        visiting.add(i)
        try:
            for rel in relative_pos[i]:
                if rel[0] == 1:
                    a, b = rel[1], rel[2]
                    one = dfs2(a)
                    if one is None:
                        continue
                    x1, y1 = one
                    two = dfs2(b)
                    if two is None:
                        continue
                    x2, y2 = two
                    pos[i] = ((x1+x2)//2, (y1+y2)//2)
                    return pos[i]
                elif rel[0] == 2:
                    a, b = rel[1], rel[2]
                    one = dfs2(a) # middle 
                    if one is None:
                        continue
                    x1, y1 = one
                    two = dfs2(b) # one side
                    if two is None:
                        continue
                    x2, y2 = two
                    pos[i] = (2*x1-x2, 2*y1-y2)
                    return pos[i]
                elif rel[0] == 3:
                    a, (dx, dy) = rel[1], rel[2]
                    one = dfs2(a)
                    if one is None:
                        continue
                    x, y = one
                    pos[i] = (x+dx, y+dy)
                    return pos[i]
            else:
                return None
        finally:
            visiting.remove(i)
    print(dfs2(target))

solve_part1("SHOVEL")
solve_part2("X")

    