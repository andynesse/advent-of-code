def traverse(instructions, dest, map = {}):
    instruction = instructions[dest]
    
    t = instruction[0]
    match t:
        case 0:
            a = instruction[1]
            b = instruction[2]
            if a in map:
                a_dest = map[a]
            else:
                a_dest = traverse(instructions, a, map)
            if b in map:
                b_dest = map[b]
            else:
                b_dest = traverse(instructions, b, map)
            map[dest] = ( (a_dest[0] + b_dest[0])//2, ((a_dest[1] + b_dest[1])//2))
            return map[dest]
        case 1:
            a = instruction[1]
            b = instruction[2]
            map[dest] = (a, b)
            return map[dest]

        case 2:
            a = instruction[1]
            b = instruction[2]
            c = instruction[3]
            if c in map:
                c_dest = map[c]
            else:
                c_dest = traverse(instructions, c, map)
            map[dest] = ( c_dest[0] + a, c_dest[1] + b)
            return map[dest]
        case _:
            return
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
def main():
    with open('./2026/day_7/data.txt', mode='r') as file:
        lines = [ line.strip() for line in file]

    instructions = {k:v for k,v in [make_instructions(line) for line in lines]}

    print("SHOVEL:", traverse(instructions, "SHOVEL"))
if __name__ == "__main__":
    main()