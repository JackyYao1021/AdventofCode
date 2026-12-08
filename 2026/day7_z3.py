
from aocd import get_data
from z3 import Real, Solver, sat

data = get_data(year=2026, day=7)

def solve(target):
    solver = Solver()
    pos = {}

    def get_pos(label):
        if label not in pos:
            pos[label] = (
                Real(f"{label}_x"),
                Real(f"{label}_y")
            )
        return pos[label]

    for line in data.splitlines():
        arr = line.split()
        x, y = get_pos(arr[0])

        if arr[2] == "at":
            px, py = map(int, arr[3].split(","))
            solver.add(x == px, y == py)

        elif arr[2] == "between":
            x1, y1 = get_pos(arr[3])
            x2, y2 = get_pos(arr[5])

            solver.add(
                2*x == x1+x2,
                2*y == y1+y2
            )

        elif arr[3] == "from":
            dx, dy = map(int, arr[2].split(","))
            x1, y1 = get_pos(arr[4])

            solver.add(
                x == x1+dx,
                y == y1+dy
            )

    if solver.check() == sat:
        model = solver.model()
        x, y = pos[target]
        print(f"{model.eval(x)},{model.eval(y)}")


solve("SHOVEL")
solve("X")
