import numpy as np

def make_instructions(instruction):
    splitted = instruction.split(" is ")
    dest = splitted[0]
    inst = splitted[1]
    if "between" in inst:
        res = inst.split(" ")
        return dest, (0, res[-3], res[-1])
    elif inst[0] + inst[1] == "at":
        loc = inst.split(" ")[-1].split(",")
        return dest, (1, int(loc[0]), int(loc[1]))
    elif " from " in inst:
        res = inst.split(" ")
        loc = res[0].split(",")
        start = res[-1]
        return dest, (2, int(loc[0]), int(loc[1]), start)
    else:
        return 

def find_coordinates(instructions, target):
    dests = set()
    for dest, instr in instructions:
        dests.add(dest)
        if instr[0] == 0:
            dests.update(instr[1:3])
        elif instr[0] == 2:
            dests.add(instr[3])

    dests = sorted(dests)
    indices = {dest: idx for idx, dest in enumerate(dests)}
    n = len(instructions)
    matrix = np.zeros((n, len(dests)))
    values = np.zeros((n, 2))

    for i, (d, instr) in enumerate(instructions):
        t = instr[0]
        match t:
            case 0:
                # D = (a + b) / 2 => 2D -a -b = 0
                a, b = instr[1:3]
                matrix[i, indices[d]] += 2
                matrix[i, indices[a]] += -1
                matrix[i, indices[b]] += -1
            case 1:
                # A = (x,y)
                # D = A, 
                matrix[i, indices[d]] = 1
                values[i] = instr[1:3]
            case 2:
                # D = f + A => D - f =A
                x, y, f = instr[1:]
                matrix[i, indices[d]] = 1
                matrix[i, indices[f]]+= -1
                values[i] = (x, y)
            case _:
                return
    
    target_idx = indices[target]
    
    sol = np.linalg.lstsq(matrix, values, rcond=None)[0]
    res = sol[target_idx]
    return round(res[0]), round(res[1])


def main():
    with open('./2026/day_7/data.txt', mode='r') as file:
        instructions = [make_instructions(line.strip()) for line in file]
    X = find_coordinates(instructions, "X")
    print("X:", X)
    print("SHOVEL:", find_coordinates(instructions, "SHOVEL"))


if __name__ == "__main__":
    main()
