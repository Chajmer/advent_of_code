from pathlib import Path

# =============== SOLUTION PART =============== #

def count_coordinates(info, coordinate_map):
    name = info[0]

    if info[2] == 'at':
        x, y = [int(x) for x in info[-1].split(',')]
        coordinate_map[name] = (x, y)
        return True

    if info[3] == 'from':
        if info[-1] not in coordinate_map:
            return False
        x, y = coordinate_map[info[-1]]
        dx, dy = [int(x) for x in info[2].split(',')]
        coordinate_map[name] = (x + dx, y + dy)
        return True

    if info[2] == 'between':
        # A <- name -> B
        A, B = info[3], info[-1]
        if A not in coordinate_map or B not in coordinate_map:
            return False
        A, B = coordinate_map[A], coordinate_map[B]
        dx, dy = B[0] - A[0], B[1] - A[1]
        coordinate_map[name] = (A[0] + dx // 2, A[1] + dy // 2)
        return True
    
    return False


def solve(puzzle):
    GOAL = "SHOVEL"
    coordinate_map = {}
    puzzle = [x.split(' ') for x in puzzle.split('\n')]

    while GOAL not in coordinate_map:
        next_iteration = []

        for line in puzzle:
            if not count_coordinates(line, coordinate_map):
                next_iteration.append(line)

        puzzle = next_iteration

    return f"{coordinate_map[GOAL][0]},{coordinate_map[GOAL][1]}"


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
