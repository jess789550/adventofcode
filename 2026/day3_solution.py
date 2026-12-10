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


