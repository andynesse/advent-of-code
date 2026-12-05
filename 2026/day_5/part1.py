import numpy as np
def update_score(button, score):
    if "*" in button:
        return score * int("".join(list(button)[2:-1]))
    elif "/" in button:
        return score // int("".join(list(button)[2:-1]))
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
    scores = [0]
    for b1 in buttons:
        score1 = update_score(b1, 0)
        scores.append(score1)
        for b2 in buttons:
            score2 = update_score(b2, score1)
            scores.append(score1)
            for b3 in buttons:
                scores.append(update_score(b3, score2))
    distinct = set(scores)
    print(distinct)
    return sum(distinct)
if __name__ == "__main__":
    print(main())