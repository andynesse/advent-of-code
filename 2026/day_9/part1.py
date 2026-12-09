import numpy as np

    

def check_neighbors(grid, n, i, j):
    directions = np.ones(4)
    
    if j == 0 or grid[i,j-1] == "#" or grid[i, j-1] in {"|", "J", "7"}:
        directions[-1] = 0
    elif grid[i,j-1] in {"-", "F", "L"}:
        directions[-1] = 2

    if i == n-1 or grid[i+1,j] == "#" or grid[i+1, j] in {"-", "F", "7"}:
        directions[2] = 0
    elif grid[i+1,j] in {"|", "L", "J"}:
        directions[2] = 2

    if j == n-1 or grid[i,j+1] == "#" or grid[i, j+1] in {"|", "F", "L"}:
        directions[1] = 0
    elif grid[i,j+1] in {"-", "7", "J"}:
        directions[1] = 2

    if i == 0 or grid[i-1,j] == "#" or grid[i-1, j] in {"-", "J", "L"}: 
        directions[0] = 0
    elif grid[i-1,j] in {"|", "F", "7"}:
        directions[0] = 2

    return directions
def fill_grid(grid):
    change = False
    n = grid.shape[0]

    for i in range(n):
        for j in range(n):
            if grid[i,j] == ".":
                dirs = check_neighbors(grid, n, i, j)
                counts = dict(zip(*np.unique(dirs, return_counts=True)))

                if 0 in counts and counts[0] == 2 or 2 in counts and counts[2] == 2:
                    change = True
                    check = np.zeros(2)
                    if (np.array([dirs[0], dirs[2]]) == check).all() or (np.array([dirs[1], dirs[3]]) == check + 2).all():
                        grid[i, j] = "-"
                        continue
                    if (np.array([dirs[1], dirs[3]]) == check).all() or (np.array([dirs[0], dirs[2]]) == check + 2).all():
                        grid[i, j] = "|"
                        continue
                    if (dirs[:2] == check).all() or (dirs[2:] == check+2).all():
                        grid[i, j] = "7"
                        continue
                    if (dirs[1:3] == check).all() or (np.roll(dirs, 1)[0:2] == check+2).all():
                        grid[i, j] = "J"
                        continue
                    if (dirs[2:] == check).all() or (dirs[:2] == check+2).all():
                        grid[i, j] = "L"
                        continue
                    if (np.roll(dirs, 1)[0:2] == check).all() or (dirs[1:3] == check+2).all():
                        grid[i, j] = "F"
                        continue
    return change

def main():
    with open('./2026/day_9/data.txt', mode='r') as file:
        lines = [ line.strip() for line in file]
    tile_types = "#.|-F7LJ"
    times = (2, 3, 5, 7, 11, 13)
    tile_times = {tile_types[2+i]:time for i, time in enumerate(times)}

    mainboard = np.array([[tile for tile in list(line)] for line in lines])
    change = True
    while change:
        change = fill_grid(mainboard)
    print("\n".join(["".join([tile for tile in line]) for line in mainboard]))
    tot_time = 0
    n = len(mainboard)
    for i in range(n):
        for j in range(n):
            tile = mainboard[i, j]
            if not tile in tile_times:
                continue
            tot_time += (1 + i + 1000 * j) * tile_times[tile]
    print(tot_time)
    
if __name__ == "__main__":
    main()