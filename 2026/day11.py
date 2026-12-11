from aocd import get_data, get_puzzle
from functools import cache

data = get_data(day=11, year=2026)
data = get_puzzle(year=2026, day=11)._get_examples()[0].input_data
def calculate(acc, formula):
    # print(f"Calculating: {acc} {formula}")
    if formula[2] == "acc":
        if formula[3] == "+":
            acc += int(formula[4])
        else:
            acc -= int(formula[4])
    else:
        if formula[3] == "+":
            acc += int(formula[2])
        else:
            acc = int(formula[2]) - acc
    return acc

@cache
def solve_part1(acc=412):
    for line in data.splitlines():
        formula = line.split(" ")
        if len(formula) == 5:
            acc = calculate(acc, formula)
        else:
            if formula[7] == ">" and acc > int(formula[8]):
                acc = calculate(acc, formula)
            elif formula[7] == "<" and acc < int(formula[8]):
                acc = calculate(acc, formula)
                      
    # print(acc) 
    return acc
    

# solve_part1()

def reverse_calculate(acc, formula):
    if formula[2] == "acc":
        if formula[3] == "+":
            acc -= int(formula[4])
        else:
            acc += int(formula[4])
    else:
        if formula[3] == "+":
            acc -= int(formula[2])
        else:
            acc = int(formula[2]) - acc
    return acc

def merge_accs(accs):
    merged = []
    accs.sort()
    # print(f"Accs: {accs}")
    while len(accs) > 1:
        left, right = accs.pop()
        while accs and accs[-1][1] >= left-1:
            new_left, new_right = accs.pop()
            left = min(left, new_left)
            right = max(right, new_right)
        merged.append((left, right))
    if accs:
        merged.append(accs[0])
    return merged
    

def solve_part2():
    acc = 2026
    data = get_puzzle(year=2026, day=11)._get_examples()[0].input_data
    data = get_data(day=11, year=2026)
    data = data.splitlines()
    accs = [(acc, acc)]
    def level_backtrace(accs, idx):
        if idx == -1:
            return accs
        else:
            new_accs = []
            formula = data[idx].split(" ")
            if len(formula) == 5:
                for left, right in accs:
                    new_left = reverse_calculate(left, formula)
                    new_right = reverse_calculate(right, formula)
                    if new_left > new_right:
                        new_left, new_right = new_right, new_left
                    new_accs.append((new_left, new_right))
            elif len(formula) == 9:
                for left, right in accs:
                    new_left = reverse_calculate(left, formula)
                    new_right = reverse_calculate(right, formula)
                    if new_left > new_right:
                        new_left, new_right = new_right, new_left
                    if formula[7] == ">":
                        if new_left > int(formula[8]):
                            new_accs.append((new_left, new_right))
                        elif new_right > int(formula[8]):
                            new_accs.append((int(formula[8])+1, new_right))
                            
                        if right <= int(formula[8]):
                            new_accs.append((left, right))
                        elif left <= int(formula[8]):
                            new_accs.append((left, int(formula[8])))
                        
                        
                    elif formula[7] == "<":
                        if new_right < int(formula[8]):
                            new_accs.append((new_left, new_right))
                        elif new_left < int(formula[8]):
                            new_accs.append((new_left, int(formula[8])-1))
                        
                        if left >= int(formula[8]):
                            new_accs.append((left, right))
                        elif right >= int(formula[8]):
                            new_accs.append((int(formula[8]), right))
            new_accs = merge_accs(new_accs)     
            return level_backtrace(new_accs, idx-1)
    ans = level_backtrace(accs, len(data)-1)
    # print(ans)
    cnt = 0
    for left, right in ans:
        cnt += right - left + 1
    print(cnt)
    
# solve_part1(413)
solve_part2()
# print(merge_accs([(1, 5), (7, 8),(2, 6), (10,11)]))

