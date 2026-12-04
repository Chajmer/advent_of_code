from pathlib import Path

# =============== SOLUTION PART =============== #

def min_cost(barcode):

    for length in range(1, len(barcode)):
        pattern = ['?'] * length
        match = True

        for i in range(len(barcode)):
            p_i = i % length

            if pattern[p_i] == '?':
                pattern[p_i] = barcode[i]
            elif barcode[i] == '?':
                continue
            elif pattern[p_i] != barcode[i]:
                match = False
                break

        if match:
            return length

    return len(barcode)


def solve(input):
    return sum(min_cost(barcode) for barcode in input.split('\n'))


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
