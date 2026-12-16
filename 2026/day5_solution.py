###########
# PART 1
###########
from itertools import combinations

# Define microwave buttons as functions
def zero_to_three(number):
    """
    Changes all instances of 0 to 3.
    """
    new_number = []
    for n in str(number):
        if n == '0':
            new_number.append('3')
        else:
            new_number.append(n)
    return ''.join(new_number)


def divide_by_two(number):
    """
    Divides number by 2.
    """
    return number/2


def append_nine(number):
    """
    Appends 9 to the end of the number.
    """
    return int(str(number) + str(9))


def bksp(number):
    """
    Deletes the last digit.
    """
    if len(str(number)) == 1:
        return 0
    else:
        return int(str(number)[:-1])


def octal(number):
    """
    Converts number into its octal representation.
    """
    return oct(number)[2:]


def times_five(number):
    """
    Multiplies number by 5.
    """
    return number*5


def one_to_nine(number):
    """
    Changes all instances of 1 to 9.
    """
    new_number = []
    for n in str(number):
        if n == '1':
            new_number.append('9')
        else:
            new_number.append(n)
    return ''.join(new_number)


def append_four(number):
    """
    Appends 4 to end of number.
    """
    return int(str(number) + str(4))


def times_seven(number):
    """
    Multiplies number by 7.
    """
    return number*7


# Track unique microwave numbers
tracker = set()

# Loop through iterations of buttons
for i in range(1, 4):
    for combo in combinations([zero_to_three, divide_by_two, append_nine, 
                            bksp, octal, times_five, one_to_nine, 
                            append_four, times_seven]*i, i):
        result = 0
        index = 0
    
        while index < len(combo):
            result = int(combo[index](result))  # overwrite result for each func
            print(result)
            index += 1  # increment index to move onto next func
            print(index)
     
        tracker.add(result)  # add result to set
        print(tracker)

# Sum tracker
sum(tracker)


###########
# PART 2
###########

# Track unique microwave numbers
new_tracker = set()

# Loop through iterations of buttons (computer crashes)
for i in range(1, 10):
    for combo in combinations([zero_to_three, divide_by_two, append_nine, 
                            bksp, octal, times_five, one_to_nine, 
                            append_four, times_seven]*i, i):
        result = 0
        index = 0
    
        while index < len(combo):
            new_result = int(combo[index](result))
            if len(str(new_result)) < 5:
                result = int(combo[index](result))
            else:
                break
            print(result)
            index += 1  # increment index to move onto next func
            print(index)
     
        new_tracker.add(result)  # add result to set
        print(new_tracker)

# Sum tracker
sum(new_tracker)

# DeepAI
"""
Collections Deque is more efficient
https://www.geeksforgeeks.org/python/deque-in-python/
"""
from collections import deque

buttons = (
    zero_to_three, divide_by_two, append_nine,
    bksp, octal, times_five, one_to_nine,
    append_four, times_seven,
)

start = 0
new_tracker = {start}  # create set = {0}
queue = deque([start])  # start with smallest number

while queue:
    result = queue.popleft()  # removes and returns the element from the left end
    
    for button in buttons:
        next_result = int(button(result))
    
        if len(str(next_result)) <= 4 and next_result not in new_tracker:
            new_tracker.add(next_result)  # append results
            queue.append(next_result)  # track smallest result (no results if len(str) > 4)

total = sum(new_tracker)


# Reddit
"""
This solution uses match and case instead of defining button functions.
Then it loops through button combinations and stores them in a set.
https://github.com/edrumm/advent-of-code-2026/blob/master/day5/day5_pt2.py
https://www.w3schools.com/python/python_match.asp

This solution uses a bunch of if statements and regex which is not as efficient.
But it uses a class which enables easier calling of buttons.
https://github.com/chornonoh-vova/advent-of-code-2026/blob/master/day-05/solution.py
"""
