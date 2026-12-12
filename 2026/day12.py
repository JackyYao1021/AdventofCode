from aocd import get_data, get_puzzle
from heapq import heappop, heappush

data = get_data(day=12, year=2026)
# data = open("2026/test.txt").read()
# print(data)
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
def init():
    recursive_mode_dict = {}
    mundane_mode_dict = {}
    title_mode = True
    recursive_mode = True
    mundane_mode = True
    matrix = []
    for line in data.splitlines():
        if line.startswith("Room"):
            # print(f"Room: {line.strip()}")
            room_id = line.strip().split()[1][1]
        elif line == "" and title_mode:
            recursive_mode_dict[room_id] = []
            mundane_mode_dict[room_id] = []
            title_mode = False
        elif line == "" and recursive_mode:
            recursive_mode = False
            recursive_mode_dict[room_id] = matrix
            matrix = []
        elif line == "" and mundane_mode:
            mundane_mode = False
            mundane_mode_dict[room_id] = matrix
            matrix = []
        elif line == "":
            title_mode = True
            recursive_mode = True
            mundane_mode = True
        elif line != "":
            matrix.append(line.strip())
    
    mundane_mode_dict[room_id] = matrix
    return recursive_mode_dict, mundane_mode_dict
    
def check_mundane_direction(matrix):
    n = len(matrix)
    mid = n // 2  
    entrance = [(mid, 0), (0, mid), (mid, n-1), (n-1, mid)]
    def bfs(x, y):
        visited = set()
        queue = [(x, y)]
        ans = {}
        steps = 0
        while queue:
            new_queue = []
            for i, j in queue:
                if (i, j) in visited:
                    continue
                if (i, j) in entrance and (i, j) != (x, y):
                    ans[(i, j)] = steps
                
                visited.add((i, j))
                for dx, dy in DIRECTIONS:
                    nx, ny = i + dx, j + dy
                    # print(f"Checking: {(nx, ny)}")
                    # print(matrix)
                    if 0 <= nx < n and 0 <= ny < n and matrix[nx][ny] == ".":
                        new_queue.append((nx, ny))
            queue = new_queue
            steps += 1
        return ans
    
    ans = {}
    for x, y in entrance:
        ans[(x, y)] = bfs(x, y)

    return ans

def check_recursive_direction(matrix, direction_map, room_size):
    n = len(matrix)
    graph = {}
    for i, row in enumerate(matrix):
        for j, room_id in enumerate(row):
            top, left = i * room_size, j * room_size
            for (x, y), exits in direction_map[room_id].items():
                graph[(top + x, left + y)] = {
                    (top + ex, left + ey): steps for (ex, ey), steps in exits.items()
                }
                
    for (x, y), exits in graph.items():
        for dx, dy in DIRECTIONS:
            neighbor = (x + dx, y + dy)
            if neighbor in graph:
                exits[neighbor] = 1

    last = n * room_size - 1
    entrance = [(x, y) for x, y in graph if x in (0, last) or y in (0, last)]

    def dijkstra(start):
        distances = {start: 0}
        queue = [(0, start)]
        while queue:
            steps, pos = heappop(queue)
            if steps != distances[pos]:
                continue
            for neighbor, cost in graph[pos].items():
                new_steps = steps + cost
                if new_steps < distances.get(neighbor, float("inf")):
                    distances[neighbor] = new_steps
                    heappush(queue, (new_steps, neighbor))
        return {end: distances[end] for end in entrance if end != start and end in distances}

    ans = {}
    for start in entrance:
        result = dijkstra(start)
        if result:
            ans[start] = result
    # print(ans)
    return ans


def solve():
    iteration = 8
    n = len(data.splitlines())
    recursive_mode_dict, mundane_mode_dict = init()
    direction_map = {}
    for room_id, matrix in mundane_mode_dict.items():
        direction_map[room_id] = check_mundane_direction(matrix)
    # print(direction_map)
    # print(recursive_mode_dict)
    room_size = len(mundane_mode_dict["T"])
    for _ in range(iteration + 1):
        direction_map = {
            room_id: check_recursive_direction(matrix, direction_map, room_size)
            for room_id, matrix in recursive_mode_dict.items()
        }
        room_size *= len(recursive_mode_dict["T"])

    paths = direction_map["T"]
    print(paths)
    crossings = (steps for (x, y), exits in paths.items() if y == 0
                 for (ex, ey), steps in exits.items() if ey == room_size - 1)
    
    return min(crossings)
print(solve())
