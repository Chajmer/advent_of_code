from pathlib import Path
import numpy as np
import pandas as pd

# =============== SOLUTION PART =============== #

def solve(puzzle):
    GOAL = 'X'
    A, B = [], []

    for line in puzzle.split('\n'):
        match line.split():
            case [a, "is", "at", xy]:
                A.append({a: 1})
                B.append(eval(xy))
            case [a, "is", xy, "from", b]:
                A.append({a: 1, b: -1})
                B.append(eval(xy))
            case [a, "is", "between", b, "and", c]:
                A.append({a: 2, b: -1, c: -1})
                B.append((0, 0))

    A = pd.DataFrame(A).fillna(0)
    if GOAL not in A:
        return None

    res = np.linalg.lstsq(A, B, rcond=None)[0].round().astype(int)
    x, y = res[A.columns.get_loc(GOAL)]
    
    return f"{x},{y}"


# =============== TEMPLATE PART =============== #

# README INPUTS:
# Inputs are separete files in this path-name template:
# {this_file_dir}/inputs/input_*.txt

def read_input(file_name):
    with open(file_name, 'r') as file:
        return file.read().rstrip()
    
input_dir = Path(__file__).parent / 'inputs'

# Iterate over all files matching the pattern 'input_*.txt'
for input_file in sorted(input_dir.glob(f'input_*.txt')):
    print(f"Input {input_file.stem[6:]}:")
    print(solve(read_input(input_file)))

print("Test done")
