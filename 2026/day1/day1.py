from collections import Counter
from heapq import heappush, heappop
from aocd import get_data

def solve_part1():
    lines = map(int, data.splitlines())
    counter = Counter(lines)
    heap = []
    for key, value in counter.items():
        heappush(heap, (-value, key))
    ans = 1 
    for _ in range(3):
        ans *= heappop(heap)[1]
    print(ans)

def solve_part2():
    lines = map(int, data.splitlines())
    counter = Counter(lines)
    heap = []
    for key, value in counter.items():
        heappush(heap, (value, key))
    ans = 1 
    for _ in range(3):
        ans *= heappop(heap)[1]
    print(ans)

data = get_data(year=2026, day=1)
solve_part1()
solve_part2()