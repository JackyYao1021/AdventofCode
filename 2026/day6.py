from aocd import get_data, get_puzzle
from collections import defaultdict
import math
data = get_data(year=2026, day=6)
puzzle = get_puzzle(year=2026, day=6)
# data = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3
# """

def solve_part1():
    adj = defaultdict(list)
    # print(data)
    for line in data.splitlines():
        key, values = line.split("-")
        values = values.split(",")
        
        for value in values:
            adj[key].append(value)
            adj[value].append(key)
    # print(adj)
    
    corners = [key for key, value in adj.items() if len(value) == 2]
    n = len(adj)
    a = int(math.sqrt(n))
    final_nodes = set(adj.keys())
    for corner in corners[:3]:
        stack = [corner]
        visited = set()
        for _ in range(a-1):
            new_stack = set()
            for node in stack:
                nxts = adj[node]
                new_stack |= set(nxts)
                visited.add(node)
            stack = list(new_stack-visited)
        # print(stack)
        final_nodes = final_nodes.intersection(set(stack))
        
    print(final_nodes.pop())
            
            
def solve_part2():
    adj = defaultdict(list)
    for line in data.splitlines():
        key, values = line.split("-")
        values = values.split(",")

        for value in values:
            adj[key].append(value)
            adj[value].append(key)

    coordinates = {"1": (47,30),
                  "2": (29,59),
                  "3": (56,35)}
    target = "2026"
    corners = [key for key, value in adj.items() if len(value) == 2]
    def bfs(x):
        stack = [x]
        distances = {x: 0}
        manhattan_distance = 0
        while stack:
            new_stack = set()
            for node in stack:
                for nxt in adj[node]:
                    if nxt not in distances:
                        distances[nxt] = manhattan_distance + 1
                        new_stack.add(nxt)
            stack = list(new_stack)
            manhattan_distance += 1
        return distances

    x1, y1 = coordinates["1"]
    dx, dy = 0, 0

    for corner in corners:
        distances = bfs(corner)
        for sx in [-1, 1]:
            for sy in [-1, 1]:
                # find the correct orientation (sx, sy) of the grid
                for node, (px, py) in coordinates.items():
                    if distances[node] - distances["1"] != sx * (px - x1) + sy * (py - y1):
                        break
                else:
                    # print(corner, sx, sy)
                    dx += sx * (distances[target] - distances["1"])
                    dy += sy * (distances[target] - distances["1"])

    x = x1 + dx // 4
    y = y1 + dy // 4

    print(x, y)
            
solve_part1()
solve_part2()
        


            
            
        
        
    
    