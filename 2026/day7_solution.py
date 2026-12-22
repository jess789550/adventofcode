#########
# PART 1
#########
from coordinates import Coordinate
Coordinate.default_order = 'xy'

# Read files
with open("day7_input.txt") as file:
    lines = file.readlines()

# Store coordinates
coord_dict = {}


# Define function for finding known coordinates
def known_location(line_list, coord_dict):
    location = line_list[0]
    coord_list = line_list[-1].split(',')
    x_coord = int(coord_list[0])
    y_coord = int(coord_list[1])
    coord_dict[location] = Coordinate(x_coord, y_coord)
    return coord_dict


# Define function for translating coordinates
def translate_coord(line_list, coord_dict):
    location = line_list[0]
    other_location = line_list[-1]
    
    # Don't overwrite
    if location in coord_dict and other_location in coord_dict:
        return coord_dict
    
    # Get translation coordinates
    translation = line_list[2].split(',')
    translation_x_coord = int(translation[0])
    translation_y_coord = int(translation[1])
    translation_coords = Coordinate(translation_x_coord,
                                    translation_y_coord)
    
    # Get location coordinates from other_location
    if location not in coord_dict:
        try:
            other_coord = coord_dict[other_location]
            location_coord = other_coord + translation_coords
            coord_dict[location] = location_coord
            return coord_dict
        except KeyError:
            print(f"coord {other_location} not found")
     
    # Get other_location coordinates from location
    if other_location not in coord_dict:
        try:
            location_coord = coord_dict[location]
            other_coord = location_coord - translation_coords
            coord_dict[other_location] = other_coord
            return coord_dict
        except KeyError:
            print(f"coord {other_location} not found")
    
    return coord_dict


# Define function that finds midway between coordinates
def midway_coord(line_list, coord_dict):
    location_a = line_list[0]  # middle
    location_b = line_list[-3]  # side
    location_c = line_list[-1]   # side
    
    # Don't overwrite
    if location_a in coord_dict and location_b in coord_dict and location_c in coord_dict:
        return coord_dict
    
    # If sides exist
    if location_a not in coord_dict:
        try:
            location_coords_a = (coord_dict[location_b] + coord_dict[location_c]) / 2
            coord_dict[location_a] = location_coords_a
            return coord_dict
        except KeyError:
            print(f"coord {location_b} or {location_c} not found")
    
    # If middle and one side exist
    if location_c not in coord_dict:
        try:
            location_coords_a = coord_dict[location_a]  # middle
            location_coords_b = coord_dict[location_b]  # side
            
            if location_coords_a['x'] > location_coords_b['x']:
                location_coords_c_x = int(location_coords_b['x'] - (location_coords_a['x'] - location_coords_b['x']))
            else:
                location_coords_c_x = int(location_coords_b['x'] + (location_coords_a['x'] - location_coords_b['x']))
                    
            if location_coords_a['y'] > location_coords_b['y']:
                location_coords_c_y = int(location_coords_b['y'] - (location_coords_a['y'] - location_coords_b['y']))
            else:
                location_coords_c_y = int(location_coords_b['y'] + (location_coords_a['y'] - location_coords_b['y']))
        
            # Add location_c to coord_dict
            location_coords_c = Coordinate(location_coords_c_x, location_coords_c_y)
            coord_dict[location_c] = location_coords_c
            return coord_dict
        
        except KeyError:
            print(f"coord {location_a} or {location_b} not found")
     
    # If middle and one side exist
    if location_b not in coord_dict:
        try:
            location_coords_a = coord_dict[location_a]  # middle
            location_coords_c = coord_dict[location_c]  # side
            if location_coords_a['x'] > location_coords_c['x']:
                location_coords_b_x = int(location_coords_c['x'] - (location_coords_a['x'] - location_coords_c['x']))
            else:
                location_coords_b_x = int(location_coords_c['x'] + (location_coords_a['x'] - location_coords_c['x']))
                    
            if location_coords_a['y'] > location_coords_c['y']:
                location_coords_b_y = int(location_coords_c['y'] - (location_coords_a['y'] - location_coords_c['y']))
            else:
                location_coords_b_y = int(location_coords_c['y'] + (location_coords_a['y'] - location_coords_c['y']))
        
            # Add location_b to coord_dict
            location_coords_b = Coordinate(location_coords_b_x, location_coords_b_y)
            coord_dict[location_b] = location_coords_b
            return coord_dict
        
        except KeyError:
            print(f"coord {location_a} or {location_c} not found")
    
    return coord_dict


# Loop through lines
for line in lines:
    line = line.strip()
    line_list = line.split()
    if "is at" in line:
        coord_dict = known_location(line_list, coord_dict)

# Alternate between translating and finding midway coordinates
while 'SHOVEL' not in coord_dict:
    for line in lines:
        line = line.strip()
        line_list = line.split()
        if "from" in line:
            coord_dict = translate_coord(line_list, coord_dict)
        elif "between" in line:
            coord_dict = midway_coord(line_list, coord_dict)
        print(len(coord_dict))

# Print answer
print(f"SHOVEL is at {coord_dict['SHOVEL']}")

##########
# PART 2
##########

# My attempt
old_len = 0  # keep track of length of dict

# Alternate between translating and finding midway coordinates
while 'X' not in coord_dict:
    # Create coord_dict
    for line in lines:
        line = line.strip()
        line_list = line.split()
        if "from" in line:
            coord_dict = translate_coord(line_list, coord_dict)
        elif "between" in line:
            coord_dict = midway_coord(line_list, coord_dict)

    # Calculate length of dict
    new_len = len(coord_dict)

    # See if length of dict has changed
    if new_len == old_len:  # stop looping
        print("Cannot find X")
        break
    else:
        old_len = new_len

# Print answer
print(f"X is at {coord_dict['X']}")

###


# # ChatGPT spotted that there are multiple in between coordinates
"""
BH is between X and QDFJQ
BH is between CFBNGG and QDFJQ
X = CFBNGG
The following code fails.
"""

import re

coordinates = {}

# Read instructions from file
with open("coordinates.txt", "r") as file:
    instructions = [line.strip() for line in file if line.strip()]

# Keep processing until no more coordinates can be calculated
while instructions:
    remaining = []
    changed = False
    
    for line in instructions:
        kind = line[0]
    
        if kind == "fixed":
            name, point = line[1], line[2]
            coordinates[name] = (point.x, point.y)
            changed = True
    
        elif kind == "offset":
            name, delta, ref = line[1], line[2], line[3]
    
            if ref in coordinates:
                x, y = coordinates[ref]
                coordinates[name] = (
                    x + delta.x,
                    y + delta.y
                )
                changed = True
            else:
                remaining.append(line)
    
        elif kind == "between":
            mid, a, b = line[1], line[2], line[3]
    
            if a in coordinates and b in coordinates:
                x1, y1 = coordinates[a]
                x2, y2 = coordinates[b]
                coordinates[mid] = (
                    (x1+x2)/2,
                    (y1+y2)/2
                )
                changed = True
    
            elif mid in coordinates and a in coordinates:
                mx, my = coordinates[mid]
                ax, ay = coordinates[a]
                coordinates[b] = (
                    2*mx-ax,
                    2*my-ay
                )
                changed = True
    
            elif mid in coordinates and b in coordinates:
                mx, my = coordinates[mid]
                bx, by = coordinates[b]
                coordinates[a] = (
                    2*mx-bx,
                    2*my-by
                )
                changed = True
    
            else:
                remaining.append(line)
    
    instructions = remaining
    
    if not changed:
        print("Stuck:", len(instructions), "instructions remain")
        break

print("X:", coordinates.get("X"))
print("BH:", coordinates.get("BH"))
print("QDFJQ:", coordinates.get("QDFJQ"))
print("CFBNGG:", coordinates.get("CFBNGG"))



###

# DeepAI (fails)
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Coordinate:
    x: int
    y: int
    
    def __add__(self, other):
        return Coordinate(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        return Coordinate(self.x - other.x, self.y - other.y)
    
    def midpoint(self, other):
        # Use floats so odd differences are represented accurately.
        return Coordinate((self.x + other.x) / 2, (self.y + other.y) / 2)


def parse_coordinate(text):
    """Parse a coordinate pair such as '10606,13707' or '+17,-161'."""
    x, y = text.split(",")
    return int(x), int(y)


def parse_lines(lines):
    """Convert instruction lines into structured instructions."""
    instructions = []
    
    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue
    
        match = re.fullmatch(r"(\w+)\s+is\s+at\s+(-?\d+)\s*,\s*(-?\d+)", line)
        if match:
            name, x, y = match.groups()
            instructions.append(("fixed", name, Coordinate(int(x), int(y))))
            continue
    
        match = re.fullmatch(
            r"(\w+)\s+is\s+([+-]\d+)\s*,\s*([+-]\d+)\s+from\s+(\w+)",
            line,
        )
        if match:
            name, dx, dy, other = match.groups()
            instructions.append(
                ("offset", name, Coordinate(int(dx), int(dy)), other)
            )
            continue
    
        match = re.fullmatch(r"(\w+)\s+is\s+between\s+(\w+)\s+and\s+(\w+)", line)
        if match:
            middle, side_a, side_b = match.groups()
            instructions.append(("between", middle, side_a, side_b))
            continue
    
        match = re.fullmatch(
            r"(\w+)\s+is\s+([+-]\d+)\s*,\s*([+-]\d+)\s+from\s+(\w+)",
            line,
        )
        if match:
            # This form is already handled above; retained for clarity.
            pass
    
        raise ValueError(f"Can't understand instruction: {line}")
    
    return instructions


def solve(instructions):
    coordinates = {}
    
    # Load fixed coordinates first.
    for instruction in instructions:
        if instruction[0] == "fixed":
            _, name, coord = instruction
            coordinates[name] = coord
    
    changed = True
    while changed:
        changed = False
    
        for instruction in instructions:
            kind = instruction[0]
    
            if kind == "offset":
                _, name, offset, other = instruction
    
                if other in coordinates and name not in coordinates:
                    coordinates[name] = coordinates[other] + offset
                    changed = True
                elif name in coordinates and other not in coordinates:
                    coordinates[other] = coordinates[name] - offset
                    changed = True
    
            elif kind == "between":
                _, middle, side_a, side_b = instruction
    
                if side_a in coordinates and side_b in coordinates:
                    inferred = coordinates[side_a].midpoint(coordinates[side_b])
                    if middle not in coordinates:
                        coordinates[middle] = inferred
                        changed = True
    
                # If the midpoint and one endpoint are known, infer the other:
                # middle = (side_a + side_b) / 2, so side_b = 2*middle - side_a.
                if middle in coordinates and side_a in coordinates and side_b not in coordinates:
                    m, a = coordinates[middle], coordinates[side_a]
                    coordinates[side_b] = Coordinate(2 * m.x - a.x, 2 * m.y - a.y)
                    changed = True
    
                if middle in coordinates and side_b in coordinates and side_a not in coordinates:
                    m, b = coordinates[middle], coordinates[side_b]
                    coordinates[side_a] = Coordinate(2 * m.x - b.x, 2 * m.y - b.y)
                    changed = True
    
    return coordinates


with open("day7_input.txt", encoding="utf-8") as file:
    instructions = parse_lines(file)

coordinates = solve(instructions)

for name, coord in sorted(coordinates.items()):
    print(f"{name}: ({coord.x}, {coord.y})")

if "X" in coordinates:
    print(f"\nX = ({coordinates['X'].x}, {coordinates['X'].y})")
else:
    print("\nX could not be determined from the available instructions.")

###

# Reddit
"""
https://gist.github.com/HexTree/142a1505fa55a3b19634061fa9fcc3a6
This solution uses dataclasses and z3.
https://realpython.com/python-data-classes/
A Python dataclass lets you define classes for storing data with less boilerplate. 
Use @dataclass to generate .__init__(), .__repr__(), and .__eq__() automatically. 
Dataclasses allow you to create classes quickly, but you can also add defaults, custom methods, ordering, immutability, inheritance, and even slots.
https://ericpony.github.io/z3py-tutorial/guide-examples.htm
https://z3prover.github.io/papers/programmingz3.html
Z3 is a high performance theorem prover developed at Microsoft Research. 
Z3 is used in many applications such as: software/hardware verification and testing, constraint solving, analysis of hybrid systems, 
security, biology (in silico analysis), and geometrical problems.
Satisfiability Modulo Theories (SMT) problem is a decision problem for logical formulas with respect to combinations of 
background theories such as arithmetic, bit-vectors, arrays, and uninterpreted functions. 
Z3 is an efficient SMT solver with specialized algorithms for solving background theories.

https://topaz.github.io/paste/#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
This solution loops through different edges and nodes of the network of coordinates, and rotates them.

https://github.com/chornonoh-vova/advent-of-code-2026/blob/master/day-07/solution.py
This solution used Fractions to help solve simultaneous algebraic equations.
https://www.geeksforgeeks.org/python/fraction-module-python/

https://github.com/tmo1/adventofcode/blob/main/2026/07b.py
This solution used sympy to help solve simultaneous algebraic equations. 
https://www.sympy.org/en/index.html
SymPy is a Python library for symbolic mathematics. 
It aims to become a full-featured computer algebra system (CAS) while keeping the code as 
simple as possible in order to be comprehensible and easily extensible.

Reddit also explain that there are more complex and indirect relationships:
Here you can see that h and k have an indirect relationship, and m and r.
# a\\   /f   g - h - i   m - n - o
# | b.e |    |       |       |   |
# d/   \\c   j - k - l       p - q - r
"""
