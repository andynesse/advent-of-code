import numpy as np
from collections import deque

def check_neighbors(grid, pos):
    # bool mask of dirs
    return {
        "up": grid[pos[0]-1][pos[1]] != "#",
        "right": grid[pos[0]][pos[1]+1] != "#",
        "down": grid[pos[0]+1][pos[1]] != "#",
        "left": grid[pos[0]][pos[1]-1] != "#",
    }

def get_dir(key):
    directions = {
        "up":   (-1, 0),
        "right":( 0, 1),
        "down": ( 1, 0),
        "left": ( 0,-1),
    }
    return directions[key]

def connected_neighbors(grid, pos):
    nb = check_neighbors(grid, pos)
    dirs = [get_dir(key) for key in nb if nb[key]]
    return [(pos[0] + dir[0], pos[1] + dir[1]) for dir in dirs]

def bfs(connections, start):
    q = deque([start])
    dist = {start:0}

    while q:
        curr = q.popleft()
        for adj in connections[curr]:
            if adj not in dist:
                dist[adj] = dist[curr]+1
                q.append(adj)
    return dist


def make_grids(section):
    #all grids are nxn
    lines = section.split("\n")
    n = len(lines[0])
    num_grids = section.count("S")
    size = n // num_grids
    grids = []
    for i in range(num_grids):
        grid = [line[i*size: i*size+size+1] for line in lines]
        grids.append(grid)
    return grids

def make_connections(grid):
    connections = {}
    n = len(grid)-1
    for i in range(1, n):
        for j in range(1, n):
            cell = grid[i][j]
            if cell == "#":
                continue
            nb = connected_neighbors(grid, (i,j))
            connections[(i,j)] = nb
    return connections


def main():
    with open('./2026/day_10/data.txt', mode='r') as file:
        dump = "".join(file.readlines())
        sections = dump.split("\n\n")

    total = 1
    
    for section in sections:
        grids = make_grids(section)
        connections = [make_connections(grid) for grid in grids]
        local_tot = 0

        #bst every grid from start
        for i, conns in enumerate(connections):
            distances = bfs(conns, (1,1))
            n = len(grids[i])-2
            local_tot += distances[(n,n)]
        #multiply toal by local sum
        total *= local_tot
    
    print(total)
if __name__ == "__main__":
    main()