#############
# PART 1
#############

# My attempt takes too long and the computer crashes :(

from collections import Counter
import re
from itertools import combinations

# Read input file
with open('day4_input.txt', 'r') as f:
    lines = f.readlines()

# Set count = 0
count = 0

# # Loop through lines and test out finding barcodes
# for line in lines:
#     line = line.strip()
#     counter_dict = Counter(line)
#     if len(counter_dict) == 1:  # only 1 barcode label required
#         count += 1
#     elif len(counter_dict) == 2 and '?' in counter_dict:  # only 1 barcode + ?
#         count += 1
#     else:
#         for i in range(1, len(line)):  # split the line by chunks of i
#             print("Splitting into chunks of", i)
#             indexes = []
#             booleans = []
            
#             for j in range(0, len(line), i):  # Get indexes for chunks
#                 indexes.append(j)
#                 print("indexes", indexes)
            
#             for k in range(len(indexes)-2):
#                 previous = line[indexes[k]:indexes[k+1]]
#                 next = line[indexes[k+1]:indexes[k+2]]
            
#                 if previous == next:
#                     booleans.append(True)
#                 else:
#                     booleans.append(False)
            
#                 print("previous", previous)
#                 print("next", next)
#                 print("booleans", booleans)
            
#             if set(booleans) == set([True]):
#                 count += i
#                 print("count", count)
#                 break

# # Print count
# print(count)


# Make into function
def find_minimum_barcodes(line):
    """
    Loops through chunks of size 1-n to see if there are
    repeats of the same letters.
    """    
    for i in range(1, len(line)):  # split the line by chunks of i
        print("Splitting into chunks of", i)
        indexes = []
        booleans = []
        
        for j in range(0, len(line)+1, i):  # Get indexes for chunks
            indexes.append(j)
            print("indexes", indexes)
        
        for k in range(len(indexes)-2):  # Loop through chunks
            previous = line[indexes[k]:indexes[k+1]]
            next = line[indexes[k+1]:indexes[k+2]]
        
            if previous == next:  # matching chunks
                booleans.append(True)
            else:
                booleans.append(False)  # non-matching chunks
        
            print("previous", previous)
            print("next", next)
            print("booleans", booleans)
        
        if set(booleans) == set([True]):  # only matching chunks
            print(booleans, set(booleans))
            return i
    
    return len(line)  # No repeats, so each barcode must be printed


# Find number of barcodes
for line in lines:
    line = line.strip()  # Remove whitespace
    tracker = []  # Count the number of barcodes required for each combo
    
    if '?' in line:
        # Find positions of '?'
        positions = [match.start() for match in re.finditer(r'\?', line)]
    
        # Loop through combos of roygbv
        for combo in combinations('roygbv'*len(positions), len(positions)):
            # Create dictionaries to keep track of indexes for letters
            combo_dict = dict(zip(positions, combo))
            line_dict = dict(enumerate(line))
    
            # Replace '?' with 'roygbv' combo
            temp_dict = line_dict | combo_dict
            print("temp_dict", temp_dict)
    
            # Make new line
            temp_line = ''.join(temp_dict.values())
            print("temp_line", temp_line)
    
            # Find the minimum number of barcodes required for that combo
            tracker.append(find_minimum_barcodes(temp_line))
            print("tracker", tracker)
    
        # Only add the minimum number of barcodes for optimum combo
        print("combo", combo)
        print("tracker", tracker)
        count += min(tracker)
    
    else:
        count += find_minimum_barcodes(line)

# Print count
print(count)


###

# DeepAI modified my code

def minimum_instructions(barcode: str) -> int:  # same as "def minimum_instructions(barcode):"
    barcode = barcode.strip().lower()
    n = len(barcode)
    
    # catch empty barcode
    if n == 0:
        return 0
    
    # catch letters that aren't roygbv
    allowed = set("roygbv")
    invalid = set(barcode) - allowed - {"?"}  
    if invalid:
        raise ValueError(f"Invalid characters in barcode: {invalid}")
    
    # Test possible instruction lengths, shortest first.
    for length in range(1, n + 1):
        instruction = {}  # empty dict to be filled with potential barcode
    
        for i, char in enumerate(barcode):
            if char == "?":
                continue
    
            position = i % length  # index where you can repeat chunks using modulo
            if position in instruction and instruction[position] != char:  # repeats do not fit
                break
    
            instruction[position] = char  # start growing the repetitive chain
        else:  # if instruction gets printed fully
            return length
    
    return n


count = 0

for line in lines:
    barcode = line.strip()
    if barcode:
        count += minimum_instructions(barcode)  # get minimum length

print(count)



### 

# REDDIT
"""
This solution has one function that looks at chunks of letters,
one that finds the minimum number of barcodes, one that looks at a giant barcode,
and one that carries out the process. Way more efficient than my code.
https://github.com/chornonoh-vova/advent-of-code-2026/blob/master/day-04/solution.py

Even more efficient solution loops through barcodes and replaces string of '?'.
Uses modulo % to loop over chunks.
https://github.com/edrumm/advent-of-code-2026/blob/master/day4/day4_pt1.py
"""

##########
# PART 2
##########

# Keep count
new_count = 0

# Keep note of barcodes
all_barcodes = []

for line in lines:
    barcode = line.strip()
    all_barcodes.append(barcode)

# Glue barcodes together
giant_barcode = ''.join(all_barcodes)

# Get minimum length of instructions
new_count = minimum_instructions(giant_barcode)

print(new_count)