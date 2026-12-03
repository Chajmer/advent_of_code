from pathlib import Path

# =============== SOLUTION PART =============== #

def solve(input):
    grid = input.split('\n')
    result = 0

    for y in range(len(grid) - 1):
        for x in range(len(grid[0]) - 1):

            # upper left corner
            if grid[y][x] != '#':
                continue

            for nx in range(x + 1, len(grid[0])):
                for ny in range(y, len(grid[0])):

                    # right upper corner
                    if grid[ny][nx] != '#':
                        continue

                    dx, dy = nx - x, ny - y

                    if (ny + dx < 0 or ny + dx >= len(grid)    or
                        nx - dy < 0 or nx - dy >= len(grid[0]) or
                         y + dx < 0 or  y + dx >= len(grid)    or
                         x - dy < 0 or  x - dy >= len(grid[0])):
                        continue

                    if grid[ny + dx][nx - dy] == '#' and grid[y + dx][x - dy] == '#':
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
