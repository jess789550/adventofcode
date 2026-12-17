############
# PART 1
############

# Read the input file and store the data as a string
with open('day2_input.txt', 'r') as f:
    program = f.read().strip()

print(program)

# Make waypoints for the robot to follow
waypoints = 'roygbv' * len(program)

# Work out the final position of the robot after following the waypoints
index = 0

for p in program:
    print(waypoints[index])  # start point
    print(p)  # target point
    new_index = waypoints.index(p, index)  # find the next occurrence
    if new_index == index:  # if you start on r you should move to the next r
        index += 1
        new_index = waypoints.index(p, index)
    index = new_index  # set new starting point
    print(index)

print(f'Final position: {index}')

##############
# PART 2
##############

tracker = {}
count = 0

# Create dictionary to track how many times each waypoint is visited
for p in program:
    if p in tracker:
        tracker[p] += 1
    else:
        tracker[p] = 1

# Print tracker dictionary
print(tracker)

# Count the maximum distance
if 'r' in tracker:
    count += tracker['r'] * 6  # r to r is 6 steps

other_waypoints = ['v', 'b', 'g', 'y', 'o']

for waypoint in other_waypoints:
    if waypoint in tracker:
        count += (tracker[waypoint] - 1) * 6 + 5  # e.g. r to v is 5 steps, but v to v is 6 steps
    else:
        count -= 1

# Print the maximum distance
print(f'Maximum distance: {count}')

###

# Reddit
"""
This solution used modulo % to work out the number of moves and sorted the instructions
https://github.com/ExploitSage/Advent-of-Code/blob/master/2026/Day.02-Fulminating.Farmland/combined.py

This solution used collections.Counter to count the number of occurances of each instruction
https://github.com/edrumm/advent-of-code-2026/blob/master/day2/day2_pt2.py
"""
