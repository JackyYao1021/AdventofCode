from aocd import get_data, get_puzzle
from collections import deque
from heapq import heappop, heappush

boards = []
starts = []
ends = []
def build_board():
    data = get_data(day=10, year=2026)
    # data = get_puzzle(year=2026, day=10)._get_examples()[0].input_data
    board = []
    start = []
    end = set()
    top = 0
    for i, line in enumerate(data.splitlines()):
        if line == "":
            boards.append(board)
            board = []
            starts.append(start)
            start = []
            ends.append(end)
            end = set()
            top = i+1
            continue
        row = []
        for j, char in enumerate(line):
            row.append(char)
            if char == "@":
                start.append((i-top, j))
            if char == "S":
                end.add((i-top, j))
        board.append(row)
    boards.append(board)
    starts.append(start)
    ends.append(end)

def solve_part1():
    ans = 1
    for board, start_points, end_points in zip(boards, starts, ends):
        # print(start_points)
        tmp_ans = 0
        for start in start_points:
            visited = set()
            stack = [start]
            depth = 0
            find = False
            while stack:
                new_stack = []
                for x, y in stack:
                    if (x, y) in visited:
                        continue
                    visited.add((x, y))
                    # print(f"Visiting: {(x, y)}")
                    if (x, y) in end_points:
                        # depth += 1
                        find = True
                        break
                    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < len(board) and 0 <= ny < len(board[0]) and board[nx][ny] != "#":
                            new_stack.append((nx, ny))
                if find: 
                    break
                stack = new_stack
                depth += 1
            tmp_ans += depth
        ans *= tmp_ans
        print(ans)

def shortest_broadcast(board, start_points, end_points):
    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
    cells = [(x, y) for x, row in enumerate(board)
             for y, char in enumerate(row) if char != "#"]
    cell_ids = {point: i for i, point in enumerate(cells)}
    moves = [tuple(cell_ids.get((x + dx, y + dy), i)
                   for dx, dy in directions)
             for i, (x, y) in enumerate(cells)]

    distance = [-1] * len(cells)
    queue = deque(cell_ids[point] for point in end_points)
    for point in queue:
        distance[point] = 0
    while queue:
        point = queue.popleft()
        for next_point in moves[point]:
            if distance[next_point] == -1:
                distance[next_point] = distance[point] + 1
                queue.append(next_point)

    start = tuple(cell_ids[point] for point in start_points)

    def heuristic(points):
        return max((distance[point] for point in points), default=0)

    best_g = {start: 0}
    infinity = float("inf")
    heap = [(heuristic(start), 0, start)]
    while heap:
        _, negative_g, points = heappop(heap)
        g = -negative_g
        if g != best_g[points]:
            continue
        if all(distance[point] == 0 for point in points):
            return g

        for direction in range(4):
            new_points = tuple(moves[point][direction] for point in points)
            new_g = g + 1
            if new_g >= best_g.get(new_points, infinity):
                continue
            best_g[new_points] = new_g
            heappush(heap, (new_g + heuristic(new_points), -new_g, new_points))

def solve_part2():
    ans = 1
    for board, start_points, end_points in zip(boards, starts, ends):
        depth = shortest_broadcast(board, start_points, end_points)
        print(f"Depth: {depth}")
        ans *= depth
        print(ans)
    return ans


if __name__ == "__main__":
    build_board()
    # solve_part1()
    solve_part2()
