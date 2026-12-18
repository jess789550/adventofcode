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
    
    if location in coord_dict:
        return coord_dict
    
    translation = line_list[2].split(',')
    translation_x_coord = int(translation[0])
    translation_y_coord = int(translation[1])
    translation_coords = Coordinate(translation_x_coord,
                                    translation_y_coord)
    other_location = line_list[-1]
    try:
        other_coord = coord_dict[other_location]
        location_coord = other_coord + translation_coords
        coord_dict[location] = location_coord
    except KeyError:
        print(f"coord {other_location} not found")
    return coord_dict


# Define function that finds midway between coordinates
def midway_coord(line_list, coord_dict):
    location_a = line_list[0]  # middle
    location_b = line_list[-3]  # side
    location_c = line_list[-1]   # side
    
    if location_a in coord_dict and location_b in coord_dict and location_c in coord_dict:
        return coord_dict
    
    # If sides exist
    try:
        location_coords_a = (coord_dict[location_b] + coord_dict[location_c]) / 2
        coord_dict[location_a] = location_coords_a
        return coord_dict
    except KeyError:
        print(f"coord {location_b} or {location_c} not found")
    
    # If middle and one side exist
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

# Alternate between translating and finding midway coordinates
while 'X' not in coord_dict:
    for line in lines:
        line = line.strip()
        line_list = line.split()
        if "from" in line:
            coord_dict = translate_coord(line_list, coord_dict)
        elif "between" in line:
            coord_dict = midway_coord(line_list, coord_dict)
        print(len(coord_dict))

# Print answer
print(f"X is at {coord_dict['X']}")
