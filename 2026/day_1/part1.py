from math import prod
def main():
    ids_dict = {}
    with open('./2026/day_1/data.txt', mode='r') as file:
        for line in file:
            line = line.strip()
            num = int(line)
            if num not in ids_dict:
                ids_dict[num] = 1
                continue
            ids_dict[num] += 1
    sorted_dict = {k: v for k, v in sorted(ids_dict.items(), key=lambda item: item[1], reverse=True)}
    return prod(list(sorted_dict.keys())[:3])

if __name__ == "__main__":
    print(main())