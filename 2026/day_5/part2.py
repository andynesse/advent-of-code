import numpy as np
def update_score(button, score):
    if "*" in button:
        return score * int(button[2])
    elif "/" in button:
        return score // int(button[2])
    elif "->" in button:
        s_score = str(score)
        A = button[1]
        B = button[4]
        return int(s_score.replace(A, B))
    elif "oct" in button:
        return int(oct(score)[2:])
    elif "bksp" in button:
        if len(str(score)) == 1:
            return 0
        return int("".join(list(str(score))[:-1]))
    else:
        if score == 0:
            return int(button[1])
        return int(str(score) + button[1])

def main():
    with open('./2026/day_5/data.txt', mode='r') as file:
        lines = [ line.strip() for line in file]
    line = lines[0]
    buttons = line.split(" ")

    values = set([0])
    prev_len = 0
    prev_values = values
    while prev_len < len(values) or len(values) > 10000:
        prev_len = len(values)
        change = set()
        for button in buttons:
            for v in prev_values:
                score = update_score(button, v)
                if score in values:
                    continue
                if len(str(score)) <= 4:
                    change.add(score)
        values.update(change)
        prev_values = change
    return sum(values)

if __name__ == "__main__":
    print(main())