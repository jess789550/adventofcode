#########
# PART 1
#########
import re
import copy

# Make a dictionary with all light numbers and their connections
original_light_dict = {}

# Make another dictionary with all light numbers as keys and empty sets as values
all_keys = {}

# Read input file
with open("day6_input.txt") as file:
    lines = file.readlines()
    for line in lines:
        clean_line = line.strip()  # remove whitespace at end of line
        list_line = re.split('-|,', clean_line)  # turn into list
        original_light_dict[list_line[0]] = set(list_line[1:])
        for light in list_line:
            all_keys[light] = set()

# Get proper list of all lights
light_dict = all_keys | original_light_dict

# Add all connections to all lights
for key, value in light_dict.items():
    for v in value:
        light_dict[v].add(key)

# Save copy for later
new_light_dict = copy.deepcopy(light_dict)


# Filter out the lights with less than 4 connections
def filter_dict(dictionary):
    to_remove = []  # list of keys to remove (can't change size of dict in loop)
    
    for key, value in dictionary.items():
        if len(value) < 4:  # Any light with less than 4 connections is not in the middle
            to_remove.append(key)
    
    for key in to_remove:
        dictionary.pop(key)
    
    print(to_remove)
    print(dictionary)
    
    for v in to_remove:
        for key, values in dictionary.items():
            if v in values:
                values.remove(v)
                print(f"removed {v}")
    
    print("new:", dictionary)
    
    return dictionary


# Remove lights on the outer layer and then repeat filtering
while len(light_dict) > 1:
    print("before", len(light_dict))
    filter_dict(light_dict)
    print(light_dict)
    print("after:", len(light_dict))
    
    if len(light_dict) >= 1:
        new_dict = light_dict.copy()
        print("new_dict", new_dict)
    else:
        break

# Return answers
print(new_dict)
print(f"The ID of the light in the middle is {next(iter(new_dict))}")

#########
# PART 2
#########
import math
import numpy as np
from coordinates import Coordinate

# Find demensions of grid
print(len(new_light_dict))
print(math.sqrt(len(new_light_dict)))
side_length = int(math.sqrt(len(new_light_dict)))

# Find corners of 41x41 grid
corners = []

for light in new_light_dict.items():
    if len(light[1]) == 2:
        corners.append(light)

print(corners)

# Build up top side of grid
top_row = []
start = corners[0]
adjacent = list(start[1])[0]

# Track which lights have been seen before
tracker = set([start[0], adjacent])

top_row.append(start[0])  # first light chosen at random
top_row.append(adjacent)  # Add adjacent light

while len(top_row) < side_length:
    for light in new_light_dict[adjacent]:
        next_light = new_light_dict[light]
    
        # Edges of the grid will either have 3 connections or 2
        if len(next_light) < 4 and light not in top_row:
            top_row.append(light)
            adjacent = light
            tracker.add(light)

# Add top_row to all_rows
all_rows = []
all_rows.append(top_row)


# Build up rest of grid
def get_next_row(all_rows, new_light_dict, tracker):
    """
    Use previous row of lights to make next row of lights
    using connection info.
    """
    current_row = all_rows[-1]
    next_row = []
    
    for light in current_row:
        adjacent_lights = new_light_dict[light]
        print(light)
        print(adjacent_lights)
        
        for adjacent in adjacent_lights:
            if adjacent not in tracker:
                next_row.append(adjacent)
                tracker.add(adjacent)
                print(next_row)
                print(tracker)
    
    all_rows.append(next_row)
    return all_rows, tracker


# Loop through 40 times to make grid
for i in range(side_length - 1):
    all_rows, tracker = get_next_row(all_rows, new_light_dict, tracker)
    print(i)
    print(len(all_rows))


# Find current coordinates
def find_current_coordinates(light, side_length, all_rows):
    """
    Find current coordinates of light
    """
    # Empty coordinates
    coordinates = []
    
    # Find row (y coodinate)
    for i in range(side_length):
        if light in all_rows[i]:
            k = i
    
    # Find col (x coordinate)
    for j in range(side_length):
        if light == all_rows[k][j]:
            coordinates.append(side_length - j)
    
    coordinates.append(side_length - k)
    
    return coordinates


# Change list of lists into numpy array
np_all_rows = np.array(all_rows)

# Find coordinates of lights 1-3
coord_light_1 = find_current_coordinates('1', side_length, all_rows)
coord_light_2 = find_current_coordinates('2', side_length, all_rows)
coord_light_3 = find_current_coordinates('3', side_length, all_rows)
print(f"""Current coordinates:
      Light 1: {coord_light_1}
      Light 2: {coord_light_2}
      Light 3: {coord_light_3}""")

# Check if orientation is correct otherwise rotate grid
while not coord_light_2[0] < coord_light_1[0] < coord_light_3[0]:
    np_all_rows = np.rot90(np_all_rows)  # rotate by 90 degrees
    coord_light_1 = find_current_coordinates('1', side_length, np_all_rows)
    coord_light_2 = find_current_coordinates('2', side_length, np_all_rows)
    coord_light_3 = find_current_coordinates('3', side_length, np_all_rows)

# Current 2026 coordinates
coord_light_2026 = find_current_coordinates('2026', side_length, np_all_rows)

# Translation of coordinates
new_coord_light_2026 = Coordinate([47, 30], order='xy') - \
    Coordinate(coord_light_1, order='xy') + \
    Coordinate(coord_light_2026, order='xy')

print(new_coord_light_2026)

###

# Reddit
"""
A lot of the other solutions are inefficient like mine. 
They also identify corners and edges, and transform the grid to the correct orientation.
https://github.com/chornonoh-vova/advent-of-code-2026/blob/master/day-06/solution.py
https://github.com/RD-Dev-29/advent-of-code-2026/blob/main/code_files/day6.py
https://github.com/osalbahr/competitive-programming/blob/main/adventofcode/2026/day06-2.py
https://github.com/darkvoid97/Advent-of-Code/blob/main/2026/Day%2006/day6.py
"""

###

# ChatGPT

from collections import defaultdict, deque
import math
import numpy as np
from coordinates import Coordinate


# ============================================================
# PART 1: FIND THE MIDDLE LIGHT
# ============================================================

# Build an undirected graph of all lights
light_dict = defaultdict(set)

with open("day6_input.txt") as file:
    for line in file:
        lights = line.strip().replace(",", "-").split("-")
        light, *connections = lights
    
        for connection in connections:
            light_dict[light].add(connection)
            light_dict[connection].add(light)

# Preserve the original graph for Part 2
original_light_dict = {
    light: connections.copy()
    for light, connections in light_dict.items()
}


# Find the remaining lights by repeatedly removing
# lights with fewer than four connections.
def find_middle(graph):
    graph = {
        light: connections.copy()
        for light, connections in graph.items()
    }
    
    # Track the current degree of each light
    degrees = {
        light: len(connections)
        for light, connections in graph.items()
    }
    
    # Initially queue all lights with fewer than 4 connections
    queue = deque(
        light for light, degree in degrees.items()
        if degree < 4
    )
    
    removed = set()
    
    # Remove outer lights and update neighbouring degrees
    while queue:
        light = queue.popleft()
    
        if light in removed:
            continue
    
        removed.add(light)
    
        for neighbour in graph[light]:
            if neighbour not in removed:
                degrees[neighbour] -= 1
    
                if degrees[neighbour] < 4:
                    queue.append(neighbour)
    
    remaining = set(graph) - removed
    
    return remaining


middle_lights = find_middle(original_light_dict)

print(f"Middle light(s): {middle_lights}")

if len(middle_lights) == 1:
    middle_light = next(iter(middle_lights))
    print(f"The ID of the light in the middle is {middle_light}")


# ============================================================
# PART 2: RECONSTRUCT THE GRID
# ============================================================

# Calculate grid dimensions
number_of_lights = len(original_light_dict)
side_length = math.isqrt(number_of_lights)

if side_length ** 2 != number_of_lights:
    raise ValueError("The number of lights does not form a square grid.")


# ------------------------------------------------------------
# Find the corners
# ------------------------------------------------------------

corners = [
    light for light, connections in original_light_dict.items()
    if len(connections) == 2
]

if not corners:
    raise ValueError("No corners found.")

# Start at an arbitrary corner
start = corners[0]
adjacent = next(iter(original_light_dict[start]))

# Track visited lights
tracker = {start, adjacent}


# ------------------------------------------------------------
# Build the top row
# ------------------------------------------------------------

top_row = [start, adjacent]

while len(top_row) < side_length:
    
    next_light = next(
        (
            light for light in original_light_dict[adjacent]
            if len(original_light_dict[light]) < 4
            and light not in tracker
        ),
        None
    )
    
    if next_light is None:
        raise ValueError("Could not construct the top row.")
    
    top_row.append(next_light)
    tracker.add(next_light)
    
    adjacent = next_light


# ------------------------------------------------------------
# Build subsequent rows
# ------------------------------------------------------------

def get_next_row(current_row, graph, tracker):
    """Build the next grid row using the connections."""
    
    next_row = []
    
    for light in current_row:
        for adjacent in graph[light]:
            if adjacent not in tracker:
                next_row.append(adjacent)
                tracker.add(adjacent)
    
    return next_row


all_rows = [top_row]

for _ in range(side_length - 1):
    
    next_row = get_next_row(
        all_rows[-1],
        original_light_dict,
        tracker
    )
    
    if len(next_row) != side_length:
        raise ValueError("Grid reconstruction produced an invalid row.")
    
    all_rows.append(next_row)


# ------------------------------------------------------------
# Create coordinate lookup
# ------------------------------------------------------------

def create_coordinates(grid):
    """Map each light to its (x, y) position."""
    
    return {
        light: (x, y)
        for y, row in enumerate(grid)
        for x, light in enumerate(row)
    }


def find_current_coordinates(light, coordinates, side_length):
    """Return coordinates using the original coordinate convention."""
    
    x, y = coordinates[light]
    
    return [side_length - x, side_length - y]


# ------------------------------------------------------------
# Check grid orientation
# ------------------------------------------------------------

np_all_rows = np.array(all_rows)

def get_light_coordinates(grid):
    """Create coordinates for a given grid orientation."""
    
    coordinates = create_coordinates(grid.tolist())
    
    return {
        light: find_current_coordinates(
            light, coordinates, side_length
        )
        for light in ("1", "2", "3")
    }


# Rotate until the three lights have the correct orientation
for _ in range(4):
    
    light_coordinates = get_light_coordinates(np_all_rows)
    
    coord_light_1 = light_coordinates["1"]
    coord_light_2 = light_coordinates["2"]
    coord_light_3 = light_coordinates["3"]
    
    if coord_light_2[0] < coord_light_1[0] < coord_light_3[0]:
        break
    
    np_all_rows = np.rot90(np_all_rows)
    
else:
    raise ValueError("Could not find the correct grid orientation.")


# ------------------------------------------------------------
# Find the coordinates of light 2026
# ------------------------------------------------------------

final_grid = np_all_rows.tolist()
coordinates = create_coordinates(final_grid)

coord_light_1 = find_current_coordinates(
    "1", coordinates, side_length
)

coord_light_2 = find_current_coordinates(
    "2", coordinates, side_length
)

coord_light_3 = find_current_coordinates(
    "3", coordinates, side_length
)

coord_light_2026 = find_current_coordinates(
    "2026", coordinates, side_length
)


# ------------------------------------------------------------
# Calculate translated coordinates
# ------------------------------------------------------------

print(f"""
Current coordinates:
    Light 1:    {coord_light_1}
    Light 2:    {coord_light_2}
    Light 3:    {coord_light_3}
    Light 2026: {coord_light_2026}
""")

new_coord_light_2026 = (
    Coordinate([47, 30], order="xy")
    - Coordinate(coord_light_1, order="xy")
    + Coordinate(coord_light_2026, order="xy")
)

print(f"New coordinates of light 2026: {new_coord_light_2026}")
