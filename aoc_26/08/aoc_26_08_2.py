from pathlib import Path

# =============== SOLUTION PART =============== #

def normalize(idx, lenght):
    while idx >= lenght:
        idx -= lenght
        # get triangular root
        root = int((-1 + (1 + 8 * idx)**(1/2)) / 2)
        # get base to compare with exact idx position
        triangular_base = int((1 + root) * root / 2)
        # move based on assignement structure
        idx = root * 2 - idx + triangular_base

    return idx


def solve(puzzle):
    seed, pass_start, pass_len = [x.split(': ')[1] for x in puzzle.split('\n')]
    pass_start, pass_len = 100000000000000 + int(pass_start), int(pass_len)

    res = ''

    for idx in range(pass_start - 1, pass_start + pass_len - 1):
        res += seed[normalize(idx, len(seed))]

    return res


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
