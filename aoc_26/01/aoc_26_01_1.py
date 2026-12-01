from pathlib import Path

# =============== SOLUTION PART =============== #

def solve(input):

    nums = [int(x) for x in input.split('\n')]
    counts = {}

    for n in nums:
        counts[n] = counts.get(n, 0) + 1

    counts = sorted(counts, key=lambda x: -counts[x])

    return counts[0] * counts[1] * counts[2]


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
