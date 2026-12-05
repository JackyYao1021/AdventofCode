from aocd import get_data

data = get_data(year=2026, day=5)
# data = "[9] [*9] [/2] [1->9] [oct] [bksp]"

def replace(n, a, b):
    str_n = str(n)
    str_n = str_n.replace(a, b)
    return int(str_n)

def to_octal(n):
    return int(oct(n)[2:])

def solve(value, operators, limit=float("inf")):
    if value >= limit:
        return value
    for op in operators:
        op = op[1:-1]
        if op.isdigit():
            value *= 10
            value += int(op)
        elif op[0] == "*":
            value *= int(op[1:])
        elif op[0] == "/":
            value //= int(op[1:])
        elif "->" in op:
            a, b = op.split("->")
            value = replace(value, a, b)
        elif op == "oct":
            value = to_octal(value)
        elif op == "bksp":
            value //= 10
        # print(op)
    return value
    

def solve_part1():
    values = set()
    all_operators = data.split()
    stack = [0]
    for _ in range(3):
        new_stack = []
        for value in stack:
            for op in all_operators:
                new_value = solve(value, [op])
                values.add(new_value)
                new_stack.append(new_value)
        stack = new_stack
        
    print(sum(values))
            
            
def solve_part2():
    values = set()
    all_operators = data.split()
    stack = [0]
    while stack:
        value = stack.pop()
        if value in values:
            continue
        if value >= 10000:
            continue
        for op in all_operators:
            new_value = solve(value, [op])
            values.add(value)
            stack.append(new_value)
    
    print(sum(values))
    
    
solve_part1()
solve_part2()