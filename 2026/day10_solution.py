##########
# PART 1
##########

# My attempt
"""
https://networkx.org/documentation/stable/reference/algorithms/shortest_paths.html
https://stackoverflow.com/questions/2257441/random-string-generation-with-upper-case-letters-and-digits
"""
import networkx as nx
import string
import random

# Read file
with open("day10_input.txt") as file:
    lines = [line.strip() for line in file.readlines()]

# Make note of boundaries
boundary = [len(lines)]

# Loop over input
for i in range(len(lines)):
    line = lines[i]
    if line == '':
        boundary.append(i)

# Sort boundaries
boundary.sort()

# Digest first puzzle
first_puzzle = lines[boundary[0]:boundary[1]]
print(first_puzzle)

# Get coordinates of first robot
for i in range(len(first_puzzle[2])):
    character = first_puzzle[1][i]
    if character == '@':
        first_robot_location = (1, i)  # row, column
        break

# Figure out paths for first robot
paths = {'A': first_robot_location}
tracker = ['A']

# Create an undirected weighted graph
G = nx.Graph()


# Names for nodes
def random_char(y):
    return ''.join(random.choice(string.ascii_letters) for x in range(y))


# Check if the node is a shelter
def is_shelter(direction, puzzle):
    if puzzle[direction[0]][direction[1]] == 'S':
        return direction
    return None


# Check if the node is a path
def is_path(direction, puzzle):
    if puzzle[direction[0]][direction[1]] == '.':
        return direction
    return None


# Store coordinates
def update_tracker(tracker, paths, new_tracker, puzzle):
    for item in list(tracker):
        print(item)
        location = paths[item]
        row = location[0]
        col = location[1]
        up = (row-1, col)
        down = (row+1, col)
        left = (row, col-1)
        right = (row, col+1)
        for direction in [up, down, left, right]:
            if is_shelter(direction, puzzle):
                coord = is_shelter(direction, puzzle)
                if coord not in paths.values():
                    link = 'S'
                    G.add_edge(item, link)
                    new_tracker.append(link)
                    paths[link] = coord
                    break
            if is_path(direction, puzzle):
                coord = is_path(direction, puzzle)
                if coord not in paths.values():
                    link = random_char(5)
                    G.add_edge(item, link)
                    new_tracker.append(link)
                    paths[link] = coord
        print(paths)
        print(new_tracker)
        print(G)
    return new_tracker


# Loop through tracker
while tracker:
    new_tracker = []
    new_tracker = update_tracker(tracker, paths, new_tracker, first_puzzle)
    tracker = new_tracker

# Find shortest path
unweighted_path = nx.shortest_path(G, source="A", target="S")
print(len(unweighted_path)-1)

###

# Keep track of total number of moves per puzzle
puzzle_moves = []

# Loop over puzzles
for i in range(len(boundary)-1):
    puzzle = lines[boundary[i]:boundary[i+1]]
    print(puzzle)
    robots = []
    moves = 0
    
    # Get locations of robots
    for col in range(len(puzzle[2])):
        if puzzle[2][col] == '@':  # ensure that there is a space as the first line
            robots.append((2, col))
            print(robots)
    
    # Work out shortest path for each robot
    for robot in robots:
        # Set paths and tracker and graph
        paths = {'A': robot}
        tracker = ['A']
        G = nx.Graph()
    
        # Loop through tracker
        while tracker:
            new_tracker = []
            new_tracker = update_tracker(tracker, paths, new_tracker, puzzle)
            tracker = new_tracker
    
        # Find shortest path
        unweighted_path = nx.shortest_path(G, source="A", target="S")
        print(len(unweighted_path)-1)
        moves += len(unweighted_path)-1
    
    # Store in list
    puzzle_moves.append(moves)


# Multiply moves
total = 1

for move in puzzle_moves:
    total *= move

# Print number of moves
print(f"The minimum number of moves is: {total}")

###

# DeepAI
"""
More efficient as doesn't store as much info,
uses deque and stops at shelter.
Breadth-first search.
"""

from collections import deque
from pathlib import Path

# down, up, right, left
DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def shortest_distance(grid, start):
    # Get number of rows and cols
    rows, cols = len(grid), len(grid[0])
     
    # Start coordinate is at robot's spot
    queue = deque([(start[0], start[1], 0)])
     
    # Keep track of visited coordinates
    visited = {start}
    
    while queue:
        # Take first coordinate and remove from deque
        row, col, moves = queue.popleft()
    
        # Stop at shelter
        if grid[row][col] == "S":
            return moves
    
        # up, down, right, left
        for dr, dc in DIRECTIONS:
            nr, nc = row + dr, col + dc
            # Check if valid path '.'
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and grid[nr][nc] != "#"
                and (nr, nc) not in visited
            ):
                # Add coordinates to set and deque
                visited.add((nr, nc))
                queue.append((nr, nc, moves + 1))
    
    return None  # No shelter is reachable


def solve_file(filename):
    # Read file
    text = Path(filename).read_text().strip()
     
    # Turn text into list of lines separated by region
    regions = [block.splitlines() for block in text.split("\n\n")]
     
    # Keep track of region totals
    region_totals = []
    
    # Get coordinates of robots for each region
    for region_number, grid in enumerate(regions, start=1):
        robots = [
            (r, c)
            for r, row in enumerate(grid)
            for c, tile in enumerate(row)
            if tile == "@"
        ]
    
        # Calculate total distance for each region
        total_distance = sum(shortest_distance(grid, robot) for robot in robots)
        region_totals.append(total_distance)
    
    # Multiply distances
    product = 1
    for total in region_totals:
        product *= total
    
    return region_totals, product


if __name__ == "__main__":
    totals, answer = solve_file("day10_input.txt")
    print("Region totals:", totals)
    print("Product:", answer)

###

###########
# PART 2
###########

# DeepAI
from collections import deque
from math import prod
from pathlib import Path

# Instruction order: up, down, left, right
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def shortest_instruction_count(grid):
    rows, cols = len(grid), len(grid[0])
    
    # Find positions of robots
    starts = tuple(sorted(
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if grid[r][c] == "@"
    ))
    # Find positions of shelters
    shelters = {
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if grid[r][c] == "S"
    }
    
    if not starts:
        return 0
    
    def all_in_shelters(positions):
        return all(position in shelters for position in positions)
    
    # Keep track of coordinates visited
    queue = deque([(starts, 0)])
    visited = {starts}
    
    while queue:
        # Keep track of while loop
        print(queue)
    
        # Take first coordinate and number of moves
        positions, steps = queue.popleft()
    
        # Stop if all robots in shelters
        if all_in_shelters(positions):
            return steps
    
        # Look at up/down/left/right spaces
        for dr, dc in DIRECTIONS:
            next_positions = []
    
            for r, c in positions:
                nr, nc = r + dr, c + dc
    
                # A robot stays put if the move is blocked.
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and grid[nr][nc] != "#"
                ):
                    next_positions.append((nr, nc))
                else:
                    # Robot moves to another space
                    next_positions.append((r, c))
    
            # Find next coordinate
            next_state = tuple(sorted(next_positions))
            if next_state not in visited:
                # Add to tracker
                visited.add(next_state)
                queue.append((next_state, steps + 1))
    
    raise ValueError("No instruction sequence gets every robot into a shelter.")


def solve_file(filename):
    text = Path(filename).read_text().strip()
    regions = [block.splitlines() for block in text.split("\n\n") if block.strip()]
    
    distances = [shortest_instruction_count(grid) for grid in regions]
    return distances, prod(distances)


if __name__ == "__main__":
    # The while loop goes on forever
    region_distances, answer = solve_file("day10_input.txt")
    print("Minimum instructions per region:", region_distances)
    print("Product:", answer)

###

# ChatGPT (similar to DeepAI)

from collections import deque
from math import prod


def parse_regions(filename):
    """Read regions separated by blank lines."""
    with open(filename, "r") as f:
        content = f.read().strip()
    
    return [
        region.splitlines()
        for region in content.split("\n\n")
        if region.strip()
    ]


def minimum_moves(grid):
    """Find minimum simultaneous moves for all robots."""
    
    robots = []
    shelters = set()
    walkable = set()
    
    for r, row in enumerate(grid):
        for c, char in enumerate(row):
            if char in ".@S":
                walkable.add((r, c))
    
            if char == "@":
                robots.append((r, c))
    
            elif char == "S":
                shelters.add((r, c))
    
    if len(robots) != len(shelters):
        raise ValueError(
            "Number of robots and shelters must be equal"
        )
    
    if not robots:
        return 0
    
    # Sort positions so states have a consistent representation.
    start = tuple(sorted(robots))
    
    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]
    
    queue = deque([(start, 0)])
    visited = {start}
    
    while queue:
        positions, moves = queue.popleft()
    
        # All robots must occupy shelters.
        if set(positions) == shelters:
            return moves
    
        for dr, dc in directions:
            new_positions = []
    
            for r, c in positions:
                new_pos = (r + dr, c + dc)
    
                if new_pos not in walkable:
                    break
    
                new_positions.append(new_pos)
            else:
                # All robots successfully move.
                new_state = tuple(sorted(new_positions))
    
                if new_state not in visited:
                    visited.add(new_state)
                    queue.append((new_state, moves + 1))
    
    return None  # No solution


def main():
    regions = parse_regions("day10_input.txt")
    
    region_totals = []
    
    for i, grid in enumerate(regions, start=1):
        moves = minimum_moves(grid)
    
        if moves is None:
            print(f"Region {i}: No solution")
            return
    
        print(f"Region {i}: {moves} moves")
        region_totals.append(moves)
    
    result = prod(region_totals)
    
    print("\nRegion totals:", region_totals)
    print("Product:", result)


if __name__ == "__main__":
    main()  # Prints "No solution"

###

# Reddit
"""
This solution uses python package heapq to
perform Dijkstra's algorithm for finding
the shortest path.
https://topaz.github.io/paste/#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
https://www.geeksforgeeks.org/dsa/dijkstras-shortest-path-algorithm-greedy-algo-7/

Many other solutions implement the A* algorithm
to find the shortest path which is more efficient.
https://aoc.winslowjosiah.com/solutions/2026/day/10/
https://en.wikipedia.org/wiki/A*_search_algorithm

https://github.com/chornonoh-vova/advent-of-code-2026/blob/master/day-10/solution.py

https://topaz.github.io/paste/#XQAAAQBwCQAAAAAAAAARiEJHiiMzw3cPM/1Vl+2nx/DqKkM2yi+HVdpp+qLh9J+V6t68wVys95AFxmNjzS6+9L8A4q9pWn2AZCOudzzMPhbm4379SqSRI99J6uTq4vn20fDa81ny0fN67u1Ibf2PKxHIpahwD/xIo9N3JubxVKkmszCP1CVwsRMjzaRFlnYvlWTQkAUYlQCx+rhLKeroi+VE/k0H6le+ptyaeBO9PLdODxMgQ/NlK9B5JQw4dKuE+s1clYQ8x/qiGWq/Sppv2xNOof+0KhLm+Rp5CugDc0yurfTPj4fhLEeUPMpBwJRbQbZC0mtRQYAlMQiF9xrM1IrTgj0Wh1PyGIWpZ5J92ouoH3De/PVjKXL7dYUmtMPTukdUU/2OVv1pPrqFhV0uxN4Qcw46lNT2TbDYv0g5EdDG7eUROa57Sms/Iu4gbZoW+JP23Pa9BNcDTjYfkMlDvP+G0Q2/uMpCLUwPw0b9rZwvOsEGWIFznK9USjqGZTOpVXgmstIW1NK6kMzl7tNpMvf1dk0QpZIkagKsyt6nnj4ArDaHZieZ3wBZk55oIYOgz0nyQiiYJNjwRWSwWXOZ0tepWymTwLvvLts/Nak/uMGvS+d58J40ssv2I3cUHKWT8tkfq5rvLMK/UVBs9fVITj5F79Y7yIzpSM7UTWnuFFh0yIFxT3Ar36ys6wnpdlpERz+7aSf+h85oVaBKDLE4TMcFvIghCoShTx5Bk34QCJ3gYp5FyJ6B6UHdo90ws6baBhqnMRXTq+U87LHa88XV51HGThvQ13TCC9nYcV2kyAZSDHdaQq4CoPjDgzk4zjbJpXzF8i1XezCbtyrNuM62CRMRRU45fqkP6tSbM64y3Kq64sY6nPL1R/BnhMQsoATGy5DDQ1tIf4S2YXnH3vnszlAdwU8BuAC398lnctTSmEDMoSAQ56iYfYPZlXNqTZQF215HaGO7upZIT8MCAWiL8zjd23aKbCvh2OTm9/Ku46x4kmWxiukkJSCflGNY++OHbT69wyzzAzKPuQHWpTnrb4QlKcUzD+ERlB0isH0cMUyydhbjL8inr1OIpKGflcKILnk7rzGaBtWSVoG8bemONpI2VfXCAa3hR9vWjOAaXdmTeQUyjFYIJ33iVxH+EsTaOYacx+5HESbzjEREfbcGNWvD863ye8UYTMgfSLXrfWe3I6sZl08+FfWkU19XA3NDmRZR47xpTB+Lugzclnnw4bWj68XCDpSRB6qy7DKLVhIMOgJkJzDRqIX996BNdg==

https://github.com/jad2192/advent_of_code_2026/blob/master/aoc2026/day10.py
"""
