##########
# PART 1
##########

# Read input file
with open('day3_input.txt', 'r') as f:
    input = f.readlines()

# Store coordinates
coordinates = []

for i in range(len(input)):
    line = input[i].strip()
    for j in range(len(line)):
        if line[j] == '#':
            coordinates.append((i, j))

# Count of squares
count = 0

# Figure out how many squares are present
for c in range(len(coordinates)):
    for d in range(c + 1, len(coordinates)):
        if coordinates[c][0] == coordinates[d][0]:
            point1 = coordinates[c]  # e.g (0, 0)
            print(point1)
            point2 = coordinates[d]  # e.g. (0, 1)
            print(point2)
            point3 = point1[0] + point2[1] - point1[1], point1[1]  # e.g. (1, 0)
            print(point3)
            point4 = point1[0] + point2[1] - point1[1], point2[1]  # e.g. (1, 1)
            print(point4)
            if (point3 in coordinates
                    and point4 in coordinates
                    and point1 != point3
                    and point1 != point4
                    and point2 != point3
                    and point2 != point4):
                count += 1
                print(count)

# Print the count of squares
print(count)

##########
# PART 2
##########

# My attempt (doesn't work because I counted duplicate squares)

# Debug using tracker
tracker = []

# Figure out rotational squares (also accounts for straight squares which I didn't realise)
for c in range(len(coordinates)):
    for d in range(c + 1, len(coordinates)):
        point1 = coordinates[c]
        point2 = coordinates[d]
        if point1[1] < point2[1]:
            point3 = point1[0] + abs(point2[1] - point1[1]), point1[1] - abs(point2[0] - point1[0])  # offset to left
            point4 = point2[0] + abs(point2[1] - point1[1]), point2[1] - abs(point2[0] - point1[0])  # offset to left
        else:
            point3 = point1[0] + abs(point2[1] - point1[1]), point1[1] + abs(point2[0] - point1[0])  # offset to right
            point4 = point2[0] + abs(point2[1] - point1[1]), point2[1] + abs(point2[0] - point1[0])  # offset to right
        if point3 in coordinates and point4 in coordinates:
            print(point1, point2, point3, point4)
            count += 1
            tracker.append(tuple(sorted((point1, point2, point3, point4))))  # need to sort points otherwise it won't recognise them as duplicates

print(count)
print(len(tracker))
print(len(set(tracker)))  # pull out unique values (inspired by DeepAI)

###

# Using DeepAI
with open("day3_input.txt") as f:
    points = {
        (r, c)
        for r, line in enumerate(f)  # [(0, '#.#'), (1, '.#.'), (2, '..#')] rows
        for c, char in enumerate(line.strip())  # [(0, '#'), (1, '.'), (2, '.')] cols
        if char == "#"
    }
    print(points)

squares = set()  # only count unique squares

for p1 in points:
    for p2 in points:
        if p1 >= p2:  # consider each pair only once
            continue
    
        dr = p2[0] - p1[0]  # offset row
        dc = p2[1] - p1[1]  # offset col
    
        # Rotate the side vector 90° both ways
        for rot_dr, rot_dc in ((-dc, dr), (dc, -dr)):  # right, left
            p3 = (p1[0] + rot_dr, p1[1] + rot_dc)
            p4 = (p2[0] + rot_dr, p2[1] + rot_dc)
    
            if p3 in points and p4 in points:
                squares.add(tuple(sorted((p1, p2, p3, p4))))  # store coords in set

print(len(squares))  # count how many combos are in squares


"""
This solution iterates through every possible size and shape of squares.
Then checks if all 4 corners are '#'.
https://github.com/edrumm/advent-of-code-2026/blob/master/day3/day3_pt2.py
"""
