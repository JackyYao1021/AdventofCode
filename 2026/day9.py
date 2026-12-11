from aocd import get_data, get_puzzle
from collections import defaultdict, Counter

data = get_data(year=2026, day=9).splitlines()
board = []
n = len(data)
m = len(data[0])
l2r = [[0] * m for _ in range(n)]
r2l = [[0] * m for _ in range(n)]
t2b = [[0] * m for _ in range(n)]
b2t = [[0] * m for _ in range(n)]
t2b[0] = [-1 for _ in range(m)]
b2t[-1] = [-1 for _ in range(m)]
for i in range(n):
    l2r[i][0] = -1
    r2l[i][-1] = -1
    
def solve_part1():
    total = 0
    # board = []
    
    for i, line in enumerate(data):
        row = []
        for a in line:
            row.append(a)
        board.append(row)
      
    def update_connection():
        unknown_cnt = 0
        for i in range(n):
            for j in range(m):
                if board[i][j] == "#":
                    if j+1 < m:
                        l2r[i][j+1] = -1  
                    if j-1 >= 0:
                        r2l[i][j-1] = -1
                    if i+1 < n:
                        t2b[i+1][j] = -1
                    if i-1 >= 0:
                        b2t[i-1][j] = -1
                # elif board[i][j] == ".":
                elif board[i][j] == "-":
                    l2r[i][j+1] = 1
                    r2l[i][j-1] = 1
                    if i+1 < n:
                        t2b[i+1][j] = -1
                    if i-1 >= 0:
                        b2t[i-1][j] = -1
                elif board[i][j] == "|":
                    t2b[i+1][j] = 1
                    b2t[i-1][j] = 1
                    if j+1 < m:
                        l2r[i][j+1] = -1
                    if j-1 >= 0:
                        r2l[i][j-1] = -1
                elif board[i][j] == "F":
                    l2r[i][j+1] = 1
                    t2b[i+1][j] = 1
                    if j-1 >= 0:
                        r2l[i][j-1] = -1
                    if i-1 >= 0:
                        b2t[i-1][j] = -1
                elif board[i][j] == "7":
                    r2l[i][j-1] = 1
                    t2b[i+1][j] = 1
                    if j+1 < m:
                        l2r[i][j+1] = -1
                    if i-1 >= 0:
                        b2t[i-1][j] = -1
                elif board[i][j] == "L":
                    l2r[i][j+1] = 1
                    b2t[i-1][j] = 1
                    if j-1 >= 0:
                        r2l[i][j-1] = -1
                    if i+1 < n:
                        t2b[i+1][j] = -1
                elif board[i][j] == "J":
                    r2l[i][j-1] = 1
                    b2t[i-1][j] = 1
                    if j+1 < m:
                        l2r[i][j+1] = -1
                    if i+1 < n:
                        t2b[i+1][j] = -1
                elif board[i][j] == "#":
                    if j+1 < m:
                        l2r[i][j+1] = -1
                    if j-1 >= 0:
                        r2l[i][j-1] = -1
                    if i+1 < n:
                        t2b[i+1][j] = -1
                    if i-1 >= 0:
                        b2t[i-1][j] = -1
                else:
                    unknown_cnt += 1
        return unknown_cnt
                        
    def update_board():
        for i in range(n):
            for j in range(m):
                if board[i][j] != ".":
                    continue
                if b2t[i][j] == 1 and t2b[i][j] == 1:
                    board[i][j] = "|"
                elif l2r[i][j] == 1 and r2l[i][j] == 1:
                    board[i][j] = "-"
                elif l2r[i][j] == 1 and t2b[i][j] == 1:
                    board[i][j] = "J"
                elif r2l[i][j] == 1 and t2b[i][j] == 1:
                    board[i][j] = "L"
                elif l2r[i][j] == 1 and b2t[i][j] == 1:
                    board[i][j] = "7"
                elif r2l[i][j] == 1 and b2t[i][j] == 1:
                    board[i][j] = "F"
                elif l2r[i][j] == -1 and r2l[i][j] == -1:
                    board[i][j] = "|"
                elif t2b[i][j] == -1 and b2t[i][j] == -1:
                    board[i][j] = "-"
                elif l2r[i][j] == -1 and t2b[i][j] == -1:
                    board[i][j] = "F"
                elif r2l[i][j] == -1 and t2b[i][j] == -1:
                    board[i][j] = "7"
                elif l2r[i][j] == -1 and b2t[i][j] == -1:
                    board[i][j] = "L"
                elif r2l[i][j] == -1 and b2t[i][j] == -1:
                    board[i][j] = "J"
    
    def print_board():
        for i in range(n):
            print(board[i])
        print()
    def print_connection():
        print("l2r")
        for i in range(n):
            print(l2r[i])
        print("r2l")
        for i in range(n):
            print(r2l[i])
        print("t2b")
        for i in range(n):
            print(t2b[i])
        print("b2t")
        for i in range(n):
            print(b2t[i])
        print()
            
    prev_unknown_cnt = update_connection()
    
    while True:
        update_board()
        unknown_cnt = update_connection()
        if prev_unknown_cnt == unknown_cnt:
            break
        prev_unknown_cnt = unknown_cnt
    counter = defaultdict(int)
    ans = 0
    for i in range(n):
        for j in range(m):
            k = board[i][j]
            if k == "|":
                ans += 2 * (1 + i + j * 1000)
            elif k == "-":
                ans += 3 * (1 + i + j * 1000)
            elif k == "F":
                ans += 5 * (1 + i + j * 1000)
            elif k == "7":
                ans += 7 * (1 + i + j * 1000)
            elif k == "L":
                ans += 11 * (1 + i + j * 1000)
            elif k == "J":
                ans += 13 * (1 + i + j * 1000)
    print(ans)
    with open("2026/day9_output.txt", "w") as f:
        for i in range(n):
            f.write("".join(board[i]) + "\n")



class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px != py:
            if self.rank[px] < self.rank[py]:
                px, py = py, px
            self.parent[py] = px
            if self.rank[px] == self.rank[py]:
                self.rank[px] += 1

def solve_part2():
    n = len(data)
    m = len(data[0])
    dsu = DSU(n * m)
    # Directions: down, up, right, left. Each edge is stored at both ends.
    directions = ((1, 0, b2t, t2b), (-1, 0, t2b, b2t),
                  (0, 1, r2l, l2r), (0, -1, l2r, r2l))
    pipes = {"|": (0, 1), "-": (2, 3), "F": (0, 2),
             "7": (0, 3), "L": (1, 2), "J": (1, 3)}
    cells = [(i, j) for i in range(n) for j in range(m)
             if board[i][j] != "#"]
    pending = [(i, j) for i, j in cells if board[i][j] == "."]
    active = len(cells)
    sizes = [int(board[i][j] != "#") for i in range(n) for j in range(m)]
    matrices = (board, l2r, r2l, t2b, b2t)

    def save_state():
        # find() compresses paths, so parent must be saved even for queries.
        return (
            [[row[:] for row in grid] for grid in matrices],
            dsu.parent[:], dsu.rank[:], sizes[:],
        )

    def restore_state(state):
        saved_matrices, parent, rank, saved_sizes = state
        for grid, saved in zip(matrices, saved_matrices):
            grid[:] = [row[:] for row in saved]
        dsu.parent[:] = parent
        dsu.rank[:] = rank
        sizes[:] = saved_sizes

    def set_edge(i, j, direction, value):
        di, dj, here, there = directions[direction]
        ni, nj = i + di, j + dj
        if here[i][j] not in (0, value):
            return False
        if not (0 <= ni < n and 0 <= nj < m):
            if value == 1:
                return False
            here[i][j] = -1
            return True
        if there[ni][nj] not in (0, value):
            return False

        if value == 1 and here[i][j] != 1:
            a, b = dsu.find(i * m + j), dsu.find(ni * m + nj)
            if a == b:
                if sizes[a] != active:
                    return False
            else:
                size = sizes[a] + sizes[b]
                dsu.union(a, b)
                sizes[dsu.find(a)] = size
        here[i][j] = there[ni][nj] = value
        return True

    def place(i, j, pipe):
        for direction in range(4):
            value = 1 if direction in pipes[pipe] else -1
            if not set_edge(i, j, direction, value):
                return False
        board[i][j] = pipe
        return True

    def initialize():
        for grid in matrices[1:]:
            grid[:] = [[0] * m for _ in range(n)]
        for i in range(n):
            for j in range(m):
                for direction, (di, dj, _, _) in enumerate(directions):
                    ni, nj = i + di, j + dj
                    if board[i][j] == "#" or not (0 <= ni < n and 0 <= nj < m):
                        if not set_edge(i, j, direction, -1):
                            return False
        for i, j in cells:
            pipe = board[i][j]
            if pipe != "." and (pipe not in pipes or not place(i, j, pipe)):
                return False
        return True

    def get_candidates(i, j):
        values = [here[i][j] for _, _, here, _ in directions]
        candidates = []
        for pipe, ports in pipes.items():
            if any(value not in (0, 1 if direction in ports else -1)
                   for direction, value in enumerate(values)):
                continue
            root = dsu.find(i * m + j)
            roots = {root}
            size = sizes[root]
            for direction in ports:
                if values[direction] == 1:
                    continue
                di, dj, _, _ = directions[direction]
                ni, nj = i + di, j + dj
                if not (0 <= ni < n and 0 <= nj < m):
                    break
                other = dsu.find(ni * m + nj)
                if other in roots:
                    if size != active:
                        break
                else:
                    roots.add(other)
                    size += sizes[other]
            else:
                candidates.append(pipe)
        return candidates

    def fill_forced():
        while True:
            changed = False
            for i, j in pending:
                if board[i][j] != ".":
                    continue
                candidates = get_candidates(i, j)
                if not candidates:
                    return False
                if len(candidates) == 1:
                    if not place(i, j, candidates[0]):
                        return False
                    changed = True
            if not changed:
                return True

    def choose_cell():
        choice = None
        for i, j in pending:
            if board[i][j] != ".":
                continue
            candidates = get_candidates(i, j)
            if choice is None or len(candidates) < len(choice[2]):
                choice = (i, j, candidates)
        return choice

    def valid_solution():
        return (active > 0
                and all(board[i][j] in pipes for i, j in cells)
                and len({dsu.find(i * m + j) for i, j in cells}) == 1)

    def dfs():
        if not fill_forced():
            return False
        choice = choose_cell()
        if choice is None:
            return valid_solution()

        i, j, candidates = choice
        state = save_state()
        for pipe in candidates:
            if place(i, j, pipe) and dfs():
                return True
            restore_state(state)
        return False

    initial_state = save_state()
    if not initialize() or not dfs():
        restore_state(initial_state)

    ans = 0
    for i in range(n):
        for j in range(m):
            k = board[i][j]
            if k == "|":
                ans += 2 * (1 + i + j * 1000)
            elif k == "-":
                ans += 3 * (1 + i + j * 1000)
            elif k == "F":
                ans += 5 * (1 + i + j * 1000)
            elif k == "7":
                ans += 7 * (1 + i + j * 1000)
            elif k == "L":
                ans += 11 * (1 + i + j * 1000)
            elif k == "J":
                ans += 13 * (1 + i + j * 1000)
    print(ans)

solve_part1()
solve_part2()


        
        
                
        
    
    
