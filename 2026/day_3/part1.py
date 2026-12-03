import numpy as np

def main():
    count = 0
    grid = np.array([])
    with open('./2026/day_3/data.txt', mode='r') as file:
        grid = np.array([[True if char == '#' else False for char in line.strip()] for line in file])
    for i in range(len(grid)-1):
        for j in range(len(grid)-1):
            for size in range(1, len(grid)-max(i,j)):
                if grid[i][j] and grid[i+size][j] and grid[i][j+size] and grid[i+size][j+size]:
                    count += 1
    return count
            

if __name__ == "__main__":
    print(main())