from pathlib import Path

# =============== SOLUTION PART =============== #

DIRECTIONS = [
    ( 0,  1),   # 0: down
    ( 0, -1),   # 1: up
    ( 1,  0),   # 2: right
    (-1,  0)    # 3: left
]

DIRECTION_MAP = {
    '|': {0, 1} ,
    '-': {2, 3},
    'L': {1, 2},
    'J': {1, 3},
    '7': {0, 3},
    'F': {0, 2}
}

COST_MAP = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def in_bounds(grid, x, y):
    return 0 <= x < len(grid[0]) and 0 <= y < len(grid)


def get_free_dirs(grid, x, y):
    dirs = set()

    for i, (dx, dy) in enumerate(DIRECTIONS):
        if not in_bounds(grid, x + dx, y + dy):
            continue

        elem = grid[y + dy][x + dx]

        if elem == '#':
            continue
    
        if elem == '.' or i ^ 1 in DIRECTION_MAP[elem]:
            dirs.add(i)

    return dirs


def get_connected(grid, x, y, free_dirs):
    dirs = set()

    for dir in free_dirs:
        dx, dy = DIRECTIONS[dir]

        if grid[y + dy][x + dx] != '.':
            dirs.add(dir)

    return dirs


def put_direction_char(grid, x, y, free_dirs):
    for dir_char in DIRECTION_MAP:
        if free_dirs == DIRECTION_MAP[dir_char]:
            grid[y][x] = dir_char
            return 1
    return 0


def deduce_treces(grid):
    changes = 1

    while changes != 0:
        changes = 0

        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] != '.':
                    continue

                free_dirs = get_free_dirs(grid, x, y)

                # leave '.' only if len is 2
                if len(free_dirs) > 2:
                    free_dirs = get_connected(grid, x, y, free_dirs)

                # only 2 free dirs define dir character on position
                if len(free_dirs) != 2:
                    continue

                changes += put_direction_char(grid, x, y, free_dirs)


def get_print_cost(grid):
    cost = 0

    for y in range(len(grid)):
        for x in range(len(grid[0])):
            elem = grid[y][x]

            if elem not in COST_MAP:
                continue

            cost += COST_MAP[elem] * (1 + 1000 * x + y)

    return cost


def solve(puzzle):
    grid = [list(x) for x in puzzle.split('\n')]

    deduce_treces(grid)

    return get_print_cost(grid)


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
