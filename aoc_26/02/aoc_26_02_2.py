from pathlib import Path

# =============== SOLUTION PART =============== #

def solve(input):

    pattern = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    counter = {}

    for c in input:
        counter[c] = counter.get(c, 0) + 1

    cur = 'r'
    res = counter.get('r', 0) * len(pattern)

    for c in ['v', 'b', 'g', 'y', 'o']:
        if not counter.get(c, 0):
            continue
        # travel to next right - absolute value idea shrunked on one line
        res += pattern[c] - pattern[cur] + (len(pattern) if pattern[cur] >= pattern[c] else 0)
        cur = c

        # travel n - 1 same waypoints
        res += (counter[c] - 1) * len(pattern)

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
