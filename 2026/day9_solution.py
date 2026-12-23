##########
# PART 1
##########

# Create empty list
tiles = []

# Read file
with open("day9_input.txt") as file:
    lines = file.readlines()
    for line in lines:
        # Create list of lists as easier to index
        tiles.append(list(line.strip()))


# Define function to find surrounding tiles
def surrounding_tiles(i, j, tiles, row):
    if i-1 >= 0:
        top = tiles[i-1][j]
    else:  # top row
        top = None
    if j-1 >= 0:
        left = tiles[i][j-1]
    else:  # left col
        left = None
    if i+1 <= len(tiles)-1:
        bottom = tiles[i+1][j]
    else:  # bottom row
        bottom = None
    if j+1 <= len(row)-1:
        right = tiles[i][j+1]
    else:  # right col
        right = None
    
    return top, left, bottom, right


# Define function to find F
def top_left(top, left, bottom, right):
    return ((top in ['J', 'L', '#', None, '-']
             and left in ['J', '7', '#', None, '|'])
            or (bottom in ['|', 'L', 'J']
                and right in ['-', '7', 'J']))


# Define function to find 7
def top_right(top, left, bottom, right):
    return ((top in ['J', 'L', '#', None, '-']
             and right in ['F', 'L', '#', None, '|'])
            or (bottom in ['|', 'J', 'L']
                and left in ['-', 'L', 'F']))


# Define function to find L
def bottom_left(top, left, bottom, right):
    return ((bottom in ['F', '7', '#', None, '-']
             and left in ['J', '7', '#', None, '|'])
            or (top in ['|', 'F', '7']
                and right in ['-', 'J', '7']))


# Define function to find J
def bottom_right(top, left, bottom, right):
    return ((bottom in ['F', '7', '#', None, '-']
             and right in ['F', 'L', '#', None, '|'])
            or (top in ['|', 'F', '7']
                and left in ['-', 'F', 'L']))


# Define function to find vertical connections
def vertical(top, left, bottom, right):
    return ((left in ['|', '7', 'J', '#', None]
             and right in ['|', 'F', 'L', '#', None])
            or (top in ['F', '7', '|']
                and bottom in ['L', 'J', '|']))


# Define function to find horizontal connections
def horizontal(top, left, bottom, right):
    return ((left in ['-', 'F', 'L']
             and right in ['-', '7', 'J'])
            or (top in ['-', 'L', 'J', None]
                and bottom in ['-', 'F', '7', None]))


# Check booleans
def check_booleans(tiles, i, j, boolean_list):
    if sum(boolean_list) == 1:
        if boolean_list[0]:
            tiles[i][j] = 'F'
        elif boolean_list[1]:
            tiles[i][j] = '7'
        elif boolean_list[2]:
            tiles[i][j] = 'L'
        elif boolean_list[3]:
            tiles[i][j] = 'J'
        elif boolean_list[4]:
            tiles[i][j] = '|'
        elif boolean_list[5]:
            tiles[i][j] = '-'
        else:
            print("ERROR with booleans")
        return tiles
    else:
        return tiles


# Loop through lines to fill in damanged tiles
def fill_tiles(tiles):
    for i in range(len(tiles)):
        row = tiles[i]
        for j in range(len(row)):
            tile = row[j]
            if tile == '.':
                # Determine surrounding tiles
                top, left, bottom, right = surrounding_tiles(i, j, tiles, row)
    
                # Check if top left
                top_left_boolean = top_left(top, left, bottom, right)
        
                # Check if top right
                top_right_boolean = top_right(top, left, bottom, right)
        
                # Check if bottom left
                bottom_left_boolean = bottom_left(top, left, bottom, right)
        
                # Check if bottom right
                bottom_right_boolean = bottom_right(top, left, bottom, right)
    
                # Check if between F and L or 7 and J
                vertical_boolean = vertical(top, left, bottom, right)
            
                # Check if between F and 7 or L and J
                horizontal_boolean = horizontal(top, left, bottom, right)
    
                # Update tiles
                tiles = check_booleans(tiles, i, j, [top_left_boolean,
                                                     top_right_boolean,
                                                     bottom_left_boolean,
                                                     bottom_right_boolean,
                                                     vertical_boolean,
                                                     horizontal_boolean])
    
    return tiles


# Function that counts number of '.' tiles
def count_damaged(tiles):
    count = 0
    
    for row in tiles:
        for tile in row:
            if tile == '.':
                count += 1
    
    return count


# Define initial count of '.'
previous_count = 0

# Repeat loop until no more changes
while count_damaged(tiles) != previous_count:
    previous_count = count_damaged(tiles)
    print(previous_count)
    tiles = fill_tiles(tiles)


# Define function to calculate microseconds
def microseconds(tiles):
    count = 0
     
    for i in range(len(tiles)):
        row = tiles[i]
        for j in range(len(row)):
            tile = tiles[i][j]
            match tile:
                case '|':
                    count += 2 * (1+i+j*1000)
                case '-':
                    count += 3 * (1+i+j*1000)
                case 'F':
                    count += 5 * (1+i+j*1000)
                case '7':
                    count += 7 * (1+i+j*1000)
                case 'L':
                    count += 11 * (1+i+j*1000)
                case 'J':
                    count += 13 * (1+i+j*1000)
    
    return count


# Count the microseconds (gives me 7847876079 which is wrong)
print(f"It will take {microseconds(tiles)} microseconds")

###

# Deep AI
grid = []

with open("day9_input.txt") as file:
    lines = file.readlines()
    for line in lines:
        grid.append(line.strip())

COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

# Directions: up, right, down, left
CONNECTIONS = {
    "|": {0, 2},
    "-": {1, 3},
    "F": {1, 2},
    "7": {2, 3},
    "L": {0, 1},
    "J": {0, 3},
}
DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def repair_and_total(grid):
    """grid is a list of strings. Returns (repaired_grid, total_microseconds)."""
    grid = [list(row) for row in grid]
    
    if not grid:
        return [], 0
    
    rows, cols = len(grid), len(grid[0])
    if any(len(row) != cols for row in grid):
        raise ValueError("All grid rows must have the same length.")
    
    changed = True
    while changed:
        changed = False
    
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != ".":
                    continue
    
                required = set()
                for direction, (dr, dc) in enumerate(DIRECTIONS):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        neighbor = grid[nr][nc]
                        opposite = (direction + 2) % 4
                        if neighbor in CONNECTIONS and opposite in CONNECTIONS[neighbor]:
                            required.add(direction)
    
                matches = [
                    shape for shape, links in CONNECTIONS.items()
                    if links == required
                ]
                if len(matches) == 1:
                    grid[r][c] = matches[0]
                    changed = True
    
    repaired_grid = ["".join(row) for row in grid]
    total = sum(
        COST.get(tile, 0) * (1 + r + 1000 * c)
        for r, row in enumerate(repaired_grid)
        for c, tile in enumerate(row)
    )
    return repaired_grid, total


repaired, microseconds = repair_and_total(grid)
print(repaired)
print(microseconds)  # 3452525668 is wrong too

###

# ChatGPT

from ortools.sat.python import cp_model

# Directions: N, E, S, W
tiles = {
    "|": ("N", "S"),
    "-": ("E", "W"),
    "F": ("E", "S"),
    "7": ("W", "S"),
    "L": ("N", "E"),
    "J": ("N", "W"),
}

costs = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

directions = {
    "N": (-1, 0, "S"),
    "E": (0, 1, "W"),
    "S": (1, 0, "N"),
    "W": (0, -1, "E"),
}

tile_values = {
    "|": 1,
    "-": 2,
    "F": 3,
    "7": 4,
    "L": 5,
    "J": 6,
}

value_tiles = {v: k for k, v in tile_values.items()}

# Read input
with open("day9_input.txt") as file:
    grid = [line.strip() for line in file if line.strip()]

height = len(grid)
width = len(grid[0])

assert all(len(row) == width for row in grid), \
    "Grid rows have different lengths!"

# Create model
model = cp_model.CpModel()

# Each non-obstruction tile gets an integer variable.
# 0 = empty, 1-6 = trace shapes.
variables = {}

for r in range(height):
    for c in range(width):
    
        cell = grid[r][c]
    
        if cell == "#":
            continue
    
        if cell == ".":
            lower, upper = 0, 6
        else:
            lower = upper = tile_values[cell]
    
        variables[(r, c)] = model.NewIntVar(
            lower, upper, f"tile_{r}_{c}"
        )


def has_connection(tile, direction):
    if tile == 0:
        return 0
    
    return int(direction in tiles[value_tiles[tile]])


# Create connection variables and enforce matching connections.
for (r, c), var in variables.items():
    
    for direction, (dr, dc, opposite) in directions.items():
    
        nr, nc = r + dr, c + dc
    
        current_port = model.NewBoolVar(
            f"port_{r}_{c}_{direction}"
        )
    
        model.AddAllowedAssignments(
            [var, current_port],
            [
                (t, has_connection(t, direction))
                for t in range(7)
            ]
        )
    
        # Cannot connect outside the grid.
        if not (0 <= nr < height and 0 <= nc < width):
            model.Add(current_port == 0)
            continue
    
        # Cannot connect to an obstruction.
        if grid[nr][nc] == "#":
            model.Add(current_port == 0)
            continue
    
        neighbour = variables[(nr, nc)]
    
        neighbour_port = model.NewBoolVar(
            f"port_{nr}_{nc}_{opposite}"
        )
    
        model.AddAllowedAssignments(
            [neighbour, neighbour_port],
            [
                (t, has_connection(t, opposite))
                for t in range(7)
            ]
        )
    
        model.Add(current_port == neighbour_port)


# Calculate maximum possible printing cost.
max_cost = sum(
    13 * (1 + r + 2000 * c)
    for r in range(height)
    for c in range(width)
    if grid[r][c] != "#"
)

# Filling dots has priority over minimising cost.
BIG = max_cost + 1

objective = []

# Build Boolean indicators for each possible tile.
indicators = {}

for (r, c), var in variables.items():
    
    position = 1 + r + 2000 * c
    
    for value in range(7):
    
        is_tile = model.NewBoolVar(
            f"is_{r}_{c}_{value}"
        )
    
        model.Add(var == value).OnlyEnforceIf(is_tile)
        model.Add(var != value).OnlyEnforceIf(is_tile.Not())
    
        indicators[(r, c, value)] = is_tile
    
    # Reward replacing an original dot.
    if grid[r][c] == ".":
        objective.append(
            BIG * (1 - indicators[(r, c, 0)])
        )
    
    # Penalise the weighted printing cost.
    for value, tile in value_tiles.items():
        objective.append(
            -costs[tile] * position *
            indicators[(r, c, value)]
        )

model.Maximize(sum(objective))


# Solve
solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 300
solver.parameters.num_search_workers = 8

status = solver.Solve(model)

if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print("No valid solution found.")
    raise SystemExit


# Reconstruct completed grid
result = [list(row) for row in grid]

total_cost = 0
replaced = 0
unresolved = 0
original_traces = 0

for (r, c), var in variables.items():
    
    value = solver.Value(var)
    
    if value == 0:
        unresolved += 1
        continue
    
    tile = value_tiles[value]
    result[r][c] = tile
    
    position = 1 + r + 1000 * c
    total_cost += costs[tile] * position
    
    if grid[r][c] == ".":
        replaced += 1
    else:
        original_traces += 1


# Output
print("\nCOMPLETED GRID:\n")

for row in result:
    print("".join(row))

print("\nRESULTS")
print("-------------------------")
print("Grid dimensions:", height, "x", width)
print("Original traces:", original_traces)
print("Dots replaced:", replaced)
print("Dots unresolved:", unresolved)
print("Total traces:", original_traces + replaced)
print("Total printing time:", total_cost, "microseconds")  # 8667538573 (wrong)
print("Solver status:", solver.StatusName(status))

###

# Reddit
"""
https://gist.github.com/HexTree/458a7406fbad6aac6173c06bc683d461
This solution uses collections.deque to help with evaluating each neighbour.
It figures out from each position whether N/E/S/W is positive/negative/null.
ChatGPT says it uses logical deduction and a Disjoint Set Union (DSU) data
structure to determine which connections must exist and which cannot exist.

https://github.com/chornonoh-vova/advent-of-code-2026/blob/master/day-09/solution.py
DeepAI says partially_fill() repeatedly replaces a . when its neighboring tiles 
allow exactly one shape.
fully_fill() uses backtracking to try shapes for remaining dots.
It rejects a placement if it creates a closed loop that excludes some non-obstruction cells.

https://topaz.github.io/paste/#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
This program uses backtracking to find a complete loop containing all the traces. 
It first fills in anything it can deduce logically, then tries different possibilities 
for the remaining damaged tiles until it finds a valid solution.

https://raw.githubusercontent.com/04tmoody/Advent-of-Code-2026/refs/heads/main/Day9.py
This is a grid-trace solver and interactive editor. 
It reads input.txt, automatically fills some damaged . tiles, 
shows the grid in a Pygame window so you can fill remaining tiles, 
then calculates and saves the result.
"""
