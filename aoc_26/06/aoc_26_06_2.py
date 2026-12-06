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


def get_coordinates(lights, visited, line, targets):
    coords = {}
    x = 0

    while line:
        next_line = []

        for y, id in enumerate(line):
            if id in targets:
                coords[id] = (x, y)

            for next_id in lights[id]:
                if next_id not in visited:
                    next_line.append(next_id)
                    visited.add(next_id)
                    break

        line = next_line
        x += 1

    return [coords.get(t) for t in targets]


def get_puzzle_config(lights):
    if 2026 in lights:
        return 2026, (47, 30), (29, 59), (56, 35)
    return 7, (11, 20), (10, 22), (12, 20)


def transform_to_quadrant(pt, anchor, ref, target_ref):
    x, y = pt
    ax, ay = anchor
    if (ax < ref[0]) != (ax < target_ref[0]):
        x = 2 * ax - x
    if (ay < ref[1]) != (ay < target_ref[1]):
        y = 2 * ay - y
    return (x, y)


def align_coordinate(p_final, p1, p2, p3, set1, set2, set3):
    # shift whole grid to id 1
    dx, dy = set1[0] - p1[0], set1[1] - p1[1]
    p2 = (p2[0] + dx, p2[1] + dy)
    p3 = (p3[0] + dx, p3[1] + dy)
    p_final = (p_final[0] + dx, p_final[1] + dy)

    # choose quadrant based on id 2
    p3      = transform_to_quadrant(p3,      set1, p2, set2)
    p_final = transform_to_quadrant(p_final, set1, p2, set2)

    # diagonal mirroring based on id 3
    if p3 != set3:
        dx, dy = p_final[0] - set1[0], p_final[1] - set1[1]

        if set1[1] + p3[0] - set1[0] == set3[1]:
            p_final = (set1[0] + dy, set1[1] + dx)
        else:
            p_final = (set1[0] - dy, set1[1] - dx)

    return p_final


def solve(puzzle):
    lights = create_connections(puzzle)
    corner = find_corner(lights)
    line, visited = find_edge(lights, corner)

    id_final, set1, set2, set3 = get_puzzle_config(lights)
    p1, p2, p3, p_final = get_coordinates(lights, visited, line, [1, 2, 3, id_final])

    p_final = align_coordinate(p_final, p1, p2, p3, set1, set2, set3)
    return f"{p_final[0]},{p_final[1]}"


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
