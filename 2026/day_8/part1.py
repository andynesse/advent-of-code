def main():
    with open('./2026/day_8/data.txt', mode='r') as file:
        lines = [ line.strip() for line in file]
    seed = lines[0].split(" ")[-1]
    start = int(lines[1].split(" ")[-1])
    length = int(lines[2].split(" ")[-1])
    password = seed
    n = 0

    while len(password) <= start + length:
        password += "".join(reversed(list(password)[n:n+n+1]))
        n += 1
    print(start, length)
    print("".join(list(password)[start-1: start+length-1]))

if __name__ == "__main__":
    main()