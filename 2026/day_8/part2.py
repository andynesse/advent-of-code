def L_k(n, k):
    return n + k*(k+1)//2

def main():
    with open('./2026/day_8/data.txt', mode='r') as file:
        lines = [ line.strip() for line in file]
    seed = lines[0].split(" ")[-1]
    start = int(lines[1].split(" ")[-1]) + 100000000000000
    length = int(lines[2].split(" ")[-1])

    n = len(seed)
    password = ""

    for i in range(length):
        t = start -1 + i
        while t >= n:
            k = 0
            while True:
                Lk = L_k(n, k)
                if Lk > t:
                    k -= 1
                    break
                k += 1
            t = 2*k - (t - L_k(n, k))
        password += seed[t]
        print(i, password, end = "\r")
    print("Res:", password)

if __name__ == "__main__":
    main()