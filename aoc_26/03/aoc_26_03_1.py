from pathlib import Path

# =============== SOLUTION PART =============== #

def solve(input):
    grid = input.split('\n')
    result = 0

    for y in range(len(grid) - 1):
        for x in range(len(grid[0]) - 1):

            # left upper corner
            if grid[y][x] != '#':
                continue

            # length of square side cycle
            for l in range(1, len(grid[0]) - x):

                if y + l >= len(grid):
                    break

                if grid[y][x + l] == '#' and grid[y + l][x] == '#' and grid[y + l][x + l] == '#':
                    result += 1

    return result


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
