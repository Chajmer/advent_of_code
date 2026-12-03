from pathlib import Path

# =============== SOLUTION PART =============== #

class Node:
    def __init__(self):
        self.next = None


def get_grid_dimensions(DIR_MAP, input):
    x, min_x, max_x, y, min_y, max_y = 0, 0, 0, 0, 0, 0
    
    for dir, steps, _ in input:
        x += DIR_MAP[dir][0] * int(steps)
        y += DIR_MAP[dir][1] * int(steps)

        min_x = min(min_x, x)
        max_x = max(max_x, x)
        min_y = min(min_y, y)
        max_y = max(max_y, y)

    return min_x, min_y, max_x, max_y


def make_perimeter(x, y, DIR_MAP, grid, input):
    prev = grid[y][x] = Node()
    perimeter = 0

    for dir, steps, _ in input:
        for _ in range(int(steps)):
            x += DIR_MAP[dir][0]
            y += DIR_MAP[dir][1]

            if grid[y][x] == '.':
                grid[y][x] = Node()

            prev.next = grid[y][x]
            prev = grid[y][x]
            perimeter += 1

    return perimeter


def find_point_inside(grid):
    for y in range(1, len(grid) - 1):
        inside = False

        for x in range(1, len(grid[0]) - 1):
            if grid[y][x] != '.':
                continue

            inside = False

            for nx in range(x + 1, len(grid[0])):
                if grid[y][nx] != '.' and (grid[y][nx - 1] == '.' or grid[y][nx].next == grid[y][nx - 1] or grid[y][nx - 1].next == grid[y][nx]):
                    inside = not inside
            if inside:
                return x, y
    return -1, -1


def get_inside_volume(grid, x, y, DIR_MAP):
    # bfs to find pool volume
    stack = [(x, y)]
    visited = {(x, y)}

    while stack:
        x, y = stack.pop()

        for dir in DIR_MAP.keys():
            nx, ny = x + DIR_MAP[dir][0], y + DIR_MAP[dir][1]

            if grid[ny][nx] == '.' and (nx, ny) not in visited:
                visited.add((nx, ny))
                stack.append((nx, ny))

    return len(visited)


def solve(input):
    DIR_MAP = {'R': (1, 0), 'L': (-1, 0), 'U': (0, -1), 'D': (0, 1)}

    input = [line.split(' ') for line in input.split('\n')] 

    min_x, min_y, max_x, max_y = get_grid_dimensions(DIR_MAP, input)

    # make grid with connections (linked edges)
    grid = [['.'] * (max_x - min_x + 1) for _ in range(max_y - min_y + 1)]
    perimeter = make_perimeter(-min_x, -min_y, DIR_MAP, grid, input)

    x, y = find_point_inside(grid)

    return perimeter + get_inside_volume(grid, x, y, DIR_MAP)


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
