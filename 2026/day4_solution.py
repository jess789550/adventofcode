#############
# PART 1
#############

from collections import Counter

# Read input file
with open('day4_input.txt', 'r') as f:
    lines = f.readlines()

# Set count = 0
count = 0

# Loop through lines
for line in lines:
    line = line.strip()
    counter_dict = Counter(line)
    if len(counter_dict) == 1:  # only 1 barcode label required
        count += 1
    elif len(counter_dict) == 2 and '?' in counter_dict:  # only 1 barcode + ?
        count += 1
    else:
        pass

# Print count
print(count)
