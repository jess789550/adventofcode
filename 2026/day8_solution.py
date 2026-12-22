########
# PART 1
########

# Read file
with open('day8_input.txt') as file:
    lines = file.readlines()
    seed = lines[0].split()[-1]
    pw_start = int(lines[1].split()[-1])
    pw_length = int(lines[2].split()[-1])

# Set password
pw = seed

# Set number
number = 1


# Make extending password function
def extend(pw, number):
    extension = pw[number-1:number+number-1]  # Get string
    pw += extension[::-1]  # Add reversed string
    return pw


# Make seed as long as pw_length
while len(pw) < pw_start + pw_length:
    pw = extend(pw, number)
    number += 1

# Print password
print(f"Password is: {pw[pw_start-1:pw_start+pw_length-1]}")

#########
# PART 2
#########

# My attempt (would probably take hours)

# Add 100000000000000 to the start
pw_start += 100000000000000

# Make seed as long as pw_length (takes too long)
while len(pw) < pw_start + pw_length:
    pw = extend(pw, number)
    number += 1

# Print password
print(f"Password is: {pw[pw_start-1:pw_start+pw_length-1]}")

###


# DeepAI (ERROR index out of range)
def char_at(seed, position):
    length = len(seed)
    number = 1
    
    while position >= length:
        start = number - 1
        appended_length = min(number, length - start)
        offset = position - length
    
        if offset < appended_length:
            # This position came from the reversed appended slice.
            position = start + appended_length - 1 - offset
    
        length += appended_length
        number += 1
    
    return seed[position]


def password_slice(seed, start, count):
    # start is 1-based
    return "".join(char_at(seed, start - 1 + i) for i in range(count))


part2_start = pw_start
part2 = password_slice(seed, part2_start, pw_length)
print(f"Password is: {part2}")

###


# ChatGPT (works)
def get_password(seed, start, length):
    """
    seed = str() e.g. 'abcde'
    start = int() e.g. 8
    length = int() e.g. 10
    
    The commented out section is to work out when the password extensions become 
    predictable enough that we can calculate their lengths mathematically 
    instead of storing them individually. Not necessary in my opinion.
    """
    # # Special case: a single-character seed
    # if len(seed) == 1:
    #     return seed * length
    
    # # Store the early extensions until they become complete
    # lengths = [len(seed)]  # [8]
    # extensions = []
    # number = 1
    
    # while True:
    #     old_length = lengths[-1]  # 8
    #     source_start = number - 1  # 0
    
    #     # Calculate actual extension length
    #     extension_length = min(number, old_length - source_start)  # 1
    
    #     # Stop once extensions are complete
    #     if extension_length == number:  # 1=1
    #         break
    
    #     extensions.append((old_length, extension_length, source_start))
    #     lengths.append(old_length + extension_length)
    #     number += 1
    
    #     # Print to see what the code is doing
    #     print("extensions", extensions)
    #     print("lengths", lengths)
    #     print("number", number)
    
    # # At this point, all subsequent extensions are complete
    # base_number = number - 1  # 0
    # base_length = lengths[-1]  # 8
    # print("base_number", base_number)
    # print("base_length", base_length)
    
    # Calculate password length after n extensions
    def password_length(n):
        """
        Triangluar numbers
        1 3 6 10
        Offset by length of seed (base_length)
        """
        if n <= base_number:
            print("password_length", lengths[n])
            return lengths[n]
    
        extra = n - base_number
        print("password_length", base_length + extra * (base_number + 1 + n) // 2)
        return base_length + extra * (base_number + 1 + n) // 2  # triangular numbers (see notes under Reddit)
    
    # Find the original character corresponding to a position
    def get_char(position):
        """
        binary search
        Which extension first created this position?
        """
        while position >= len(seed):
    
            # Find which extension contains this position
            low = 1
            high = base_number + 1
    
            # Increase upper bound if necessary
            while password_length(high) <= position:
                high *= 2
    
            while low < high:
                mid = (low + high) // 2
    
                if password_length(mid) > position:
                    high = mid
                else:
                    low = mid + 1
    
            number = low
            old_length = password_length(number - 1)
    
            # Position within the extension
            offset = position - old_length
    
            if number <= base_number:
                _, extension_length, source_start = extensions[number - 1]
            else:
                extension_length = number
                source_start = number - 1
    
            # Map backwards to the original character
            position = source_start + extension_length - 1 - offset
            print("position in extension", position)
    
        # Print letters
        print("letter", seed[position])
    
        return seed[position]  # will return original position of letter
    
    # Generate only the characters we actually need
    return ''.join(get_char(i) for i in range(start, start + length))  # pw_length of 8 would do the for loop 8 times


# Print password
print("Password is:", get_password(seed, pw_start - 1, pw_length))

###

# Reddit
"""
https://github.com/chornonoh-vova/advent-of-code-2026/blob/master/day-08/solution.py
I reckon ChatGPT stole code from this as it is quite similar.

https://aoc.winslowjosiah.com/solutions/2026/day/8/
This person explains the triangular numbers and how to find the triangular root.
https://en.wikipedia.org/wiki/Triangular_number
Uses the math.isqrt function (integer square root - rounds down to nearest integer)
https://www.w3schools.com/python/ref_math_isqrt.asp
"""
