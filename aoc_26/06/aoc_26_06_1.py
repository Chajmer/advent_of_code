from pathlib import Path

# =============== SOLUTION PART =============== #

def create_connections(puzzle):
    lights = {}

    for line in puzzle.split('\n'):
        id, id_list = line.split('-')
        id, id_list = int(id), [int(x) for x in id_list.split(',')]

        for e in id_list:
            lights.setdefault(e, []).append(id)
            lights.setdefault(id, []).append(e)

    return lights


def find_corner(lights):
    corner = -1

    for id in lights:
        if len(lights[id]) == 2:
            corner = id
            break

    return corner


def find_edge(lights, corner):
    edge = [corner]
    cur = corner
    visited = {corner}

    while len(lights[cur]) == 3 or len(edge) == 1:
        for id in lights[cur]:
            if len(lights[id]) < 4 and id not in visited:
                edge.append(id)
                cur = id
                visited.add(id)
                break

    return edge, visited


def get_middle(lights, visited, line, dimension):
    # cycle to middle

    for _ in range(dimension // 2):
        next_line = []
        for id in line:
            for next_id in lights[id]:
                if next_id not in visited:
                    next_line.append(next_id)
                    visited.add(next_id)
                    break
        line = next_line

    return line[dimension // 2]


def solve(puzzle):
    lights = create_connections(puzzle)

    corner = find_corner(lights)

    line, visited = find_edge(lights, corner)

    dimension = len(line)

    return get_middle(lights, visited, line, dimension)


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
