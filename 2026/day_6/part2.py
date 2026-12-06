import numpy as np
from collections import deque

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

def x_y_from_dist(d1, d2, d3):
    sol = []
    for x in range(47 - d1, 47 + d1 + 1):
        for y in range(30 - d1, 30 + d1 + 1):
            if (abs(x - 47) + abs(y - 30) == d1 and abs(x - 29) + abs(y - 59) == d2 and abs(x - 56) + abs(y - 35) == d3):
                sol.append( (x, y) )
    return sol

def grid_pos(n, corner_dists, corners, id):
    top_left = corners[0]
    top_right, bottom_left = [corner for corner in corners if corner_dists[top_left][corner] == n-1]

    d_top_left = corner_dists[top_left][id]
    d_top_right = corner_dists[top_right][id]
    d_bottom_left = corner_dists[bottom_left][id]

    row = (d_top_left - d_bottom_left + n-1) //2
    col = (d_top_left - d_top_right + n-1) // 2 
    return row, col

def main():
    with open('./2026/day_6/data.txt', mode='r') as file:
        lines = [ line.strip() for line in file]
        connections = {}
        for line in lines:
            splitted = line.split("-")
            id = int(splitted[0])
            other = [int(num) for num in splitted[1].split(",")]
            if id in connections:
                connections[id].update(other)
            else:
                connections[id] = set(other)
            for num in other:
                if num in connections:
                    connections[num].add(id)
                    continue
                connections[num] = set([id])

        corners = [key for key in connections.keys() if len(connections[key]) == 2]

        n = int(np.sqrt(len(connections)))
        corner_dists = {corner: bfs(connections, corner) for corner in corners}
        coords = []
        for id in (1,2,3,2026):
            coords.append(grid_pos(n, corner_dists, corners, id))
        coord = coords[-1]
        print(coord[1]+47-coords[0][1], -coord[0]+30+coords[0][0])
        print(coord[1]+29-coords[1][1], -coord[0]+59+coords[1][0])
        print(coord[1]+56-coords[2][1], -coord[0]+35+coords[2][0])

        return coords
if __name__ == "__main__":
    print(main())