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

def total_time(grid, tile_times):
    tot_time = 0
    n = len(grid)
    for i in range(n):
        for j in range(n):
            tile = grid[i, j]
            if not tile in tile_times:
                continue
            tot_time += (1 + i + 1000 * j) * tile_times[tile]
    return tot_time

def get_open_links(grid):
    n = grid.shape[0]
    open_links = np.zeros_like(grid, dtype=int)
    for i in range(n):
        for j in range(n):
            if grid[i,j] == ".":
                dirs = check_neighbors(grid, n, i, j)
                counts = dict(zip(*np.unique(dirs, return_counts=True)))
                if 1 in counts:
                    open_links[i,j] += counts[1]

                if 2 in counts:
                    open_links[i,j] += counts[2]

    return open_links

def validate_grid(grid):
    tot_tiles = len(grid)
    if "." in grid.values():
        return False, "Empty dots in grid"
    obstacles = list(grid.values()).count("#")
    traversable = tot_tiles - obstacles

    directions = {
        "|": ( 1 + 0j, -1 + 0j),
        "-": ( 0 + 1j,  0 - 1j),
        "F": ( 0 + 1j,  1 + 0j),
        "7": ( 0 - 1j,  1 + 0j),
        "J": ( 0 - 1j, -1 + 0j),
        "L": ( 0 + 1j, -1 + 0j),
    }
    start = (0+0j)
    pos = start
    dir = (0+1j)

    visited = set()
    while len(visited) <= traversable:
        
        if pos in visited:
            if (pos == start):
                if len(visited) == traversable:
                    return True
                return False, f"Not long enough, got length {len(visited)}, should be {traversable}"
            return False, "Position already visited"
        visited.add(pos)
        tile = grid[pos]
        
        if tile == "#":
            return False, "Stepped on obstacle"
        elif tile in directions:
            dirs = directions[tile]
            new_dir = dirs[0]
            if -new_dir == dir:
                new_dir = dirs[1]
            dir = new_dir
            pos += dir
        else:
            return False, f"Unknown tile {tile}"
    return False, "Too long, something went wrong here, maybe inf cycle?"

def cycle_detect(grid, start, dir, directions, visited = set()):
    curr = start
    visited.add(curr)
    curr = start + dir
    while not curr in visited:
        visited.add(curr)
        tile = grid[curr]
        if not tile in directions:
            return False
        dirs = directions[tile]
        new_dir = dirs[0]
        if -new_dir == dir:
            new_dir = dirs[1]
        dir = new_dir
        curr += dir
    return True
def has_cycle(grid):
    directions = {
        "|": ( 1 + 0j, -1 + 0j),
        "-": ( 0 + 1j,  0 - 1j),
        "F": ( 0 + 1j,  1 + 0j),
        "7": ( 0 - 1j,  1 + 0j),
        "J": ( 0 - 1j, -1 + 0j),
        "L": ( 0 + 1j, -1 + 0j),
    }

    visited = set()
    for k in grid:
        if k in visited and grid[k] in directions:
            continue
        if cycle_detect(grid, k, directions[grid[k]][0], directions, visited):
            return True
    return False

def main():
    with open('./2026/day_9/ex_data_solved.txt', mode='r') as file:
        lines = [ line.strip() for line in file]
    tile_types = "#.|-F7LJ"
    times = (2, 3, 5, 7, 11, 13)
    tile_times = {tile_types[2+i]:time for i, time in enumerate(times)}

    mainboard_arr = np.array([[tile for tile in list(line)] for line in lines])
    mainboard_dict = {(i+j*1j):tile for i, line in enumerate(list(lines)) for j, tile in enumerate(line) }
    change = True
    while change:
        change = fill_grid(mainboard_arr)
    open_links = get_open_links(mainboard_arr)
    
    #print(mainboard_arr, open_links, sep = "\n")
    print(validate_grid(mainboard_dict))
    print(has_cycle(mainboard_dict))
    tot_time = total_time(mainboard_arr, tile_times)
    
    print(tot_time)
    
if __name__ == "__main__":
    main()