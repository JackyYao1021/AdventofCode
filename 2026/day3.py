from aocd import get_data
data = get_data(year=2026, day=3)

def solve_part1():
    lines = data.splitlines()
    grid = []
    for line in lines:
        row = []
        for c in line:
            if c == "#":
                row.append(True)
            else:
                row.append(False)
        grid.append(row)
    n = len(grid)
    m = len(grid[0])
    ans = 0
    for x1 in range(n):
        for y1 in range(m):
            if grid[x1][y1]:
                for y2 in range(y1+1, m):
                    if x1 + y2 - y1 >= n:
                        break
                    if grid[x1 + y2 - y1][y1] and grid[x1 + y2 - y1][y2] and grid[x1][y2]:
                        ans += 1
    print(ans)
    
def solve_part2():
    lines = data.splitlines()
    grid = []
    for line in lines:
        row = []
        for c in line:
            if c == "#":
                row.append(True)
            else:
                row.append(False)
        grid.append(row)
    n = len(grid)
    m = len(grid[0])
    ans = 0
    for x1 in range(n):
        for y1 in range(m):
            for x2 in range(n):
                for y2 in range(m):
                    if x1 == x2 and y1 == y2:
                        continue
                    if grid[x1][y1] and grid[x2][y2]:
                        x1, y1 = x1, y1
                        x2, y2 = x2, y2
                        dx = x2 - x1
                        dy = y2 - y1
                        x3 = x1 - dy
                        y3 = y1 + dx
                        x4 = x2 - dy
                        y4 = y2 + dx
                        if 0 <= x3 < n and 0 <= y3 < m and 0 <= x4 < n and 0 <= y4 < m:
                            if grid[x3][y3] and grid[x4][y4]:
                                ans += 1
            
    print(ans // 4)

solve_part1()
solve_part2()
            