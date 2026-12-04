def num_instructions(barcode):
    n = len(barcode)
    for instr in range(1, n):


        slots = {}
        check = True
        for i, c in enumerate(barcode):
            if c == '?': continue

            slot = i % instr
            if slot in slots and slots[slot] != c:
                check = False
                break
            slots[slot] = c
        if check:
            return instr
    return n

def main():
    s = 0
    with open('./2026/day_4/data.txt', mode='r') as file:
        barcodes = [ line.strip() for line in file]
    
    
    for i, barcode in enumerate(barcodes):
        s += num_instructions(barcode)
    return s  

if __name__ == "__main__":
    print(main())