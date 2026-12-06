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
        corner_dists = [bfs(connections, corner) for corner in corners]
        mid = [node for node in connections if len({dist[node] for dist in corner_dists}) == 1][0]
        return mid
if __name__ == "__main__":
    print(main())