import heapq
from itertools import count

def manhattan_distance(position1, position2):
    x1, y1 = position1
    x2, y2 = position2
    return abs(x1 - x2) + abs(y1 - y2)

def find_path(grid, start, goal):
    if not grid.is_walkable(*start):
        return None
    if not grid.is_walkable(*goal):
        return None
    if start == goal:
        return [start]

    open_list = []
    counter = count()

    heapq.heappush(
        open_list,
        (
            manhattan_distance(start, goal),
            0,
            next(counter),
            start
        )
    )

    came_from = {}
    g_score = {start: 0}
    closed_set = set()

    while open_list:
        f_score, current_cost, _, current = heapq.heappop(
            open_list
        )
        if current in closed_set:
            continue
        if current_cost != g_score.get(current):
            continue

        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            return path
        closed_set.add(current)
        for neighbour in grid.get_neighbours(*current):
            if neighbour in closed_set:
                continue
            tentative_g = current_cost + 1
            if tentative_g < g_score.get(neighbour, float('inf')):
                came_from[neighbour] = current
                g_score[neighbour] = tentative_g
                h_score = manhattan_distance(neighbour, goal)
                f_score = tentative_g + h_score
                heapq.heappush(
                    open_list,
                    (
                        f_score,
                        tentative_g,
                        next(counter),
                        neighbour
                    )
                )
    return None

def get_next_step(grid, start, goal):
    path = find_path(grid, start, goal)
    if path is None:
        return None
    if len(path) < 2:
        return start
    return path[1]