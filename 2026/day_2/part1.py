def main():
    sequence = "roygbv"
    total_dist = 0
    with open('./2026/day_2/data.txt', mode='r') as file:
        for line in file:
            line = line.strip()
            for char in line:
                curr = total_dist % 6
                for i in range(1,7):
                    if sequence[(curr+i) % 6] == char:
                        total_dist+=i
                        break

        return total_dist

if __name__ == "__main__":
    print(main())