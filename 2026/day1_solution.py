############
# PART 1
############
# Create tracker dict
tracker = dict()

# Loop through input file
with open("day1_input.txt", "r") as f:
    lines = f.readlines()
    for line in lines:
        line = line.strip()
        if line in tracker:
            tracker[line]+=1
        else:
            tracker[line]=1

# View tracker
print(tracker)

# Sort tracker by value
sorted = dict(sorted(tracker.items(), key=lambda item: item[1]))
print(sorted)

# Get the last three items in the sorted dict
last_three = list(sorted.keys())[-3:]
print(last_three)

# Multiply the last three items in the sorted dict
product_last_three = 1

for i in last_three:
    print(i)
    product_last_three *= int(i)

print(f"The answer to part 1 is: {product_last_three}")

############
# PART 2
############
# Get the first three items in the sorted dict
first_three = list(sorted.keys())[:3]
print(first_three)

# Multiply the first three items in the sorted dict
product_first_three = 1

for i in first_three:
    print(i)
    product_first_three *= int(i)

print(f"The answer to part 2 is: {product_first_three}")

###########
# More efficient solutions from Reddit
###########
"""
# Uses collections counter https://www.geeksforgeeks.org/python/counters-in-python-set-1/
https://github.com/edrumm/advent-of-code-2026

# Another method
https://github.com/ExploitSage/Advent-of-Code
"""

