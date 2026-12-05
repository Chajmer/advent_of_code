from pathlib import Path

# =============== SOLUTION PART =============== #

def op(button, time, times):
    LIMIT = 10000
    res = None

    match button:
        case _ if button.isdigit():
            res = int(f"{time}{button}")
        case _ if button[0] == '*':
            res = time * int(button[1:])
        case _ if button[0] == '/':
            res = time // int(button[1:])
        case _ if '->' in button:
            A, B = button.split('->')
            res = int(str(time).replace(A, B))
        case "oct":
            res = int(oct(time)[2:])
        case "bksp" if time >= 10:
            res = int(str(time)[:-1])

    if res is not None and res < LIMIT:
        times.add(res)


def solve(input):
    buttons = [b[1:-1] for b in input.split(' ')]

    times = {0}

    while True:
        level = list(times)

        for button in buttons:
            for time in level:
                op(button, time, times)

        if set(level) == times:
            break

    return sum(times)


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
