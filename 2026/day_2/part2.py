def main():
    distances = {'o':1, 'y':2, 'g':3, 'b':4, 'v': 5, 'r':6}
    sequence = "roygbv"
    total_dist = 0
    with open('./2026/day_2/data.txt', mode='r') as file:
        for line in file:
            line = line.strip()
            
            new_string = ""
            for char in list(reversed(distances.keys())):
                new_string += char*line.count(char)

            for char in new_string:
                curr = total_dist % 6
                for i in range(1,7):
                    if sequence[(curr+i) % 6] == char:
                        total_dist+=i
                        break

        return total_dist

if __name__ == "__main__":
    print(main())