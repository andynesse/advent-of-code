import heapq
import numpy as np
from collections import deque, defaultdict

def bfs(end, connections, directions):
    dist = {pos:0 for pos in end}
    q = deque(end)

    while q:
        curr = q.popleft()
        for dir in directions:
            adj = curr + dir
            if adj in connections and adj not in dist:
                dist[adj] = dist[curr]+1
                q.append(adj)
    return dist



def a_star(start_pos, dist, path_cells, directions):
    start = frozenset(start_pos)
    seen = {start: 0}
    #init f,g,h
    heap = [(max(dist[pos] for pos in start), 0, start)]
    while heap:
        f,g, curr = heapq.heappop(heap)
        if f == g:
            return g
        if g > seen[curr]:
            continue
        for dir in directions:
            nxt = frozenset(pos + dir if pos + dir in path_cells else pos for pos in curr)
            if seen.get(nxt, g+2) > g+1:
                seen[nxt] = g + 1
                h = max(dist[pos] for pos in nxt)
                heapq.heappush(heap, (g+1+h, g+1, nxt))

def main():
    with open('./2026/day_10/data.txt', mode='r') as file:
        sections = []
        for section in file.read().strip().split("\n\n"):
            cells = defaultdict(list)
            for i, row in enumerate(section.splitlines()):
                for j, ch in enumerate(row):
                    cells[ch].append(j + i* 1j)
            path_cells = set(cells["."]) | set(cells["@"]) | set(cells["S"])
            sections.append((cells["@"], cells["S"], path_cells))

    directions = [1, -1, 1j, -1j]
    total = 1
    
    for start, end, path_cells in sections:
        #bfs for group distances
        dist = bfs(end, path_cells, directions)
        #a* search
        local_tot = a_star(start, dist, path_cells, directions)
        total *= local_tot
    
    print(total)
if __name__ == "__main__":
    main()