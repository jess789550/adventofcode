#########
# PART 1
#########

# Read file
with open('day11_input.txt') as file:
    lines = [line.strip() for line in file.readlines()]

# Start at 2026
acc = 2026

# Loop through lines
for line in lines:
    equation = line[6:]
    if 'if' in equation:
        # https://www.programiz.com/python-programming/methods/built-in/eval#google_vignette
        equation += ' else acc'
        acc = eval(equation)
    else:
        acc = eval(equation)

# Print ID of final location
print(f"The ID is {acc}")

####################

#########
# PART 2
#########

# My attempt (takes too long)

# Start at 2026
acc = 2026

# Loop through lines backwards
for line in list(reversed(lines)):
    equation = line[6:]
    
    # Opposite sum
    if ' + ' in equation:
        new_equation = equation.replace(' + ', ' - ')
    else:
        new_equation = equation.replace(' - ', ' + ')
    print(new_equation)
    
    # Need else, if 'if' is in equation
    if 'if' in new_equation:
        # https://www.programiz.com/python-programming/methods/built-in/eval#google_vignette
        new_equation += ' else acc'
        acc = eval(new_equation)
    else:
        acc = eval(new_equation)
    print(acc)

a_solution = acc  # 14985263440702 is one solution but need to find others

# Set answer as 2026
acc = 2026

# Keep track of number of items
count = 0

# Loop through upper limits until no longer 2026
while acc == 2026:
    # Add to count
    count += 1
     
    # Change start number
    acc = a_solution
     
    # Loop through lines
    for line in lines:
        equation = line[6:]
        if 'if' in equation:
            # https://www.programiz.com/python-programming/methods/built-in/eval#google_vignette
            equation += ' else acc'
            acc = eval(equation)
        else:
            acc = eval(equation)
    
    # Find upper bound
    a_solution += 1
    print(acc)
    print(count)
    print(a_solution)

# Reset parameters
a_solution = acc  # 14985263440702 is one solution but need to find others

# Set answer as 2026
acc = 2026

# Loop through lower limits until no longer 2026
while acc == 2026:
    # Add to count
    count += 1
     
    # Change start number
    acc = a_solution
     
    # Loop through lines
    for line in lines:
        equation = line[6:]
        if 'if' in equation:
            # https://www.programiz.com/python-programming/methods/built-in/eval#google_vignette
            equation += ' else acc'
            acc = eval(equation)
        else:
            acc = eval(equation)
    
    # Find lower bound
    a_solution -= 1
    print(acc)
    print(count)
    print(a_solution)

# Print ID
print(f"The total number of items is {count}")

###

# DeepAI
import re

ADD_RE = re.compile(
    r"^\s*acc\s*=\s*acc\s*([+-])\s*(-?\d+)"
    r"(?:\s+if\s+acc\s*(<|>)\s*(-?\d+))?\s*$"
)
FLIP_RE = re.compile(
    r"^\s*acc\s*=\s*(-?\d+)\s*-\s*acc"
    r"(?:\s+if\s+acc\s*(<|>)\s*(-?\d+))?\s*$"
)


def parse(line):
    m = ADD_RE.match(line)
    if m:
        sign, amount, op, threshold = m.groups()
        amount = int(amount) * (1 if sign == "+" else -1)
        return ("add", amount, op, int(threshold) if threshold else None)
    
    m = FLIP_RE.match(line)
    if m:
        value, op, threshold = m.groups()
        return ("flip", int(value), op, int(threshold) if threshold else None)
    
    if line.strip():
        raise ValueError(f"Unrecognized instruction: {line.rstrip()}")
    return None


def condition_holds(x, op, threshold):
    if op is None:
        return True
    return x < threshold if op == "<" else x > threshold


def reverse_one(after, instruction):
    kind, value, op, threshold = instruction
    
    # Both operations are reversible.
    if kind == "add":
        before = after - value
    else:  # after = value - before
        before = value - after
    
    # The condition is evaluated on the value before the instruction.
    return before if condition_holds(before, op, threshold) else None


def main():
    with open("day11_input.txt", encoding="utf-8") as f:
        instructions = [parsed for line in f if (parsed := parse(line))]
    
    acc = 2026
    
    for instruction in reversed(instructions):
        acc = reverse_one(acc, instruction)
        if acc is None:
            print("No starting value can produce 2026 while executing every instruction.")
            return
    
    print("Starting value:", acc)


if __name__ == "__main__":
    main()  # Fails to find a solution

###

# ChatGPT
import re


def merge(ranges):
    """Merge overlapping or adjacent integer ranges."""
    if not ranges:
        return []
    
    ranges.sort()
    result = [ranges[0]]
    
    for lo, hi in ranges[1:]:  # compare second range onwards
        a, b = result[-1]  # compare range before that
    
        if lo <= b + 1:  # see if low end of 2nd range is lower than high end of 1st range (overlap)
            result[-1] = (a, max(b, hi))
        else:
            result.append((lo, hi))
    
    return result


def condition_ranges(lo, hi, op, n):
    """Return the portions of [lo, hi] satisfying a condition."""
    
    # Find min/max number of range of solutions
    if op is None:
        return [(lo, hi)]
    
    if op == '<':
        return [(lo, min(hi, n - 1))] if lo < n else []
    
    if op == '>':
        return [(max(lo, n + 1), hi)] if hi > n else []
    
    if op == '<=':
        return [(lo, min(hi, n))] if lo <= n else []
    
    if op == '>=':
        return [(max(lo, n), hi)] if hi >= n else []
    
    if op == '==':
        return [(n, n)] if lo <= n <= hi else []
    
    if op == '!=':
        result = []
        if lo < n:
            result.append((lo, min(hi, n - 1)))
        if hi > n:
            result.append((max(lo, n + 1), hi))
        return result


def complement(op):
    """
    Reverse operations
    """
    return {
        '<': '>=',
        '>': '<=',
        '<=': '>',
        '>=': '<',
        '==': '!=',
        '!=': '=='
    }[op]


# Parse instructions
instructions = []

for line in lines:
    equation = line.strip()[6:]
    
    # Find 'if' in equation
    match = re.fullmatch(
        r'(.*?)\s+if\s+acc\s*(<=|>=|==|!=|<|>)\s*(-?\d+)',
        equation
    )
    
    # Get equation, comparative operation, and threshold
    if match:
        expression, op, threshold = match.groups()
        threshold = int(threshold)
    else:
        expression = equation
        op = None
        threshold = None
    
    # Determine if add or subtract
    add = re.fullmatch(r'acc\s*\+\s*(-?\d+)', expression)
    subtract = re.fullmatch(r'(-?\d+)\s*-\s*acc', expression)
    
    # Add operation, number, op, threshold to instructions list
    if add:
        instructions.append(('add', int(add.group(1)), op, threshold))
    elif subtract:
        instructions.append(('subtract', int(subtract.group(1)), op, threshold))
    else:
        raise ValueError(f"Unknown instruction: {line}")


# Start with the required final answer
possible = [(2026, 2026)]

# Work backwards and loop through instructions
for operation, number, op, threshold in reversed(instructions):
    
    previous = []
    
    for lo, hi in possible:
    
        # Reverse the mathematical operation
        if operation == 'add':
            a, b = lo - number, hi - number
        else:
            a, b = number - hi, number - lo
    
        # Values where the instruction executed
        previous.extend(
            # Add ranges of possible answers for equation
            condition_ranges(a, b, op, threshold)
        )
    
        # Values where the instruction was skipped
        if op is not None:
            previous.extend(
                condition_ranges(
                    # Flip comparative op sign
                    lo, hi, complement(op), threshold
                )
            )
    
    # Grow list of possible solutions at this stage
    # Merge ranges together so unique solutions
    possible = merge(previous)
    
    print(f"Instructions remaining: "
          f"{len(instructions) - instructions.index((operation, number, op, threshold)) - 1}"
          f" | Ranges: {len(possible)}")


# Results (sum ranges of possible answers)
total = sum(hi - lo + 1 for lo, hi in possible)

print("\nPART 2 ANSWERS")
print("Number of possible starting values:", total)

###

# Reddit
"""
These solutions were similar to ChatGPT.
It reversed the instructions and operations,
then merged the ranges.
https://topaz.github.io/paste/#XQAAAQCGDwAAAAAAAAARiEJHiiMzw3cPM/1Vl+2nx/DqKkM2yi+AsNSFTsn6zL0sfFjBDkuyHadDvmJ3BFW5RO9rV1/udwMFVkhU5DmgZpLJdwuds1vl5lfCnn0ZulaRXPfJ7XX3Gl9LyoGkzDDV+oE+ITowGTG4yGiQBv1gCAsKy/WJeZMH9K0qiEVNv3P7sQTR12Cla76JyAx8ocGFR7LDAz/MyH8p33HmZxNvo0r9l/wCzw9r2cycft4sHVMzxEvxhVaPFX9pusIeHIrM7o9IQGBdS5pCNxouRMtVGXCtiTsFjHQMre9E08jqqCqs599tcponJFDti39aTEDjQezfH79YkqYM/ssR5AuGmKggpPI+PXy4tjFqOkyW56FU+VBZd5b5E9UTxlJvi3XUAKxXCmhqRe0PUJ6+SLOLiy3GD0xMSr3uV6jwG9ghcNc7lnTMnrzodsk9QE5r8CY7irFZFh1w3+JnM38VXLjlWCY+0FDIa46jjKlBg5hf/U5n+Wyf7zCmssGlUvDQfpYntV5CMqYgTSCjgfx/lAi8LlQi5u7m1fN8xXSpjPRZ1z0YLhSiU16KrHzEhfeYtRRhQgQ7iMBowscsXt22NUcM0QWFp5B9zg66qBQbA19H1b1zxBqZzWm4uxs82sfRfF+x3adzzb7KpknQJ6k93FlRC7wW1B/nEC4JkyqxKcSdS/0xP0drGsH4WXC2eWWv0hkPKYJ1zwc66hduIMCzIkxjIO8tjHU0KKRnf8sXRMJ5eRf0EeA/WYi+z1qhf+ylJniPRgoKr2x1nY4UpGfIZcFak5Ird+5a0fp9Uqy1bSgir5gdCDsVVPP49j6GUG3J9vKhrHkNwuUxQw0xyjea0tHsec3L8kqoPSUAizTkbxcQ/AC7JoH16AvyqoHO96kKs6tzCDsIklv65jb2fKfzpTpAl/t2cWU3oL5Z0tuRPscEHxVIGwHjw4A+p4j5B14dhsgNHNQEFK+cF1+A1zE+ew4WiXlkP8VJY+heyg9sS+iDt2fsngb7guczPou9B0D2LmbKHzn8oUQTCvz71T1845zELKS7h/2sSFEqgBjzL20w3Tx1Jk4EelXx1/ENYoyRc+sAAOIVSnxfhsxHuMx+H7xiuLPsrXgNy3aOP5qn2TS5yQiodB65XolbDA1UZPzR3Caa2PkaQ+g9JhIP8fzjPmJlcr7CtHDDfWJYeIx32nDLRVjxiBQf3wNdjxGlWaxcyzqL4wyCuEA+8AhtOKiY011dQ0jNCgdEEZQUrwJPFqjUu7EhMwnB8aIpmt1bXIpiyi9aEcH0tRkgauv104fqpP1zIwymXVGRV3yLMjieKP84aKM5WnzTW+zrAzGe5tsNDeEntmqqTdHsMjELTQBZltsVPKskaAwFdgpXQfvAqeFs06e+wviEtiIQblBX6gWuBAV6ddXDAYbEMaZlpWHWra1xWKINpWE7tovtTqAw53mqvsl4hXheh7ms9i3/Vh9gQtZ9BBjw8hZIj6XJvjSw+5ZnXpaF+iLyO26Y7aruwlpCPTIOd2cJFwWD9Ybfi4eR5fq5jwHXEXgAbYHsc4P2bKPq0d3m3v9eqdIulChe9Z9Kda73nc1U7jXEVVcA9KWHEAWcax4IszrGb21K/2PQHYYyPhsOzURDx2e4hyeywy9/xfZCEprS8r/JUbUK6UVsVFNZ769e8CftDd/o62ZbhZ/ubJzueQ+KYaC2cmAVrRi6SQLzIQiZwkAX+cO9b14GqBiWSsG71PgfM+EgegnS4OMtCkASB3nXOdZXm+RjI6XY7AQ++j/rmiAAsnG3NcntzLv5Q7KA9Lj/90oncA==

https://aoc.winslowjosiah.com/solutions/2026/day/11/

This solution tracks all possible accumulator values at once, 
represented as inclusive integer ranges paired with counts. 
For conditional instructions, it splits ranges into values that take the 
operation and values that skip it, then transforms the operated ranges. 
At the end, it sums the counts of possible outcomes whose ranges contain 2026.
https://github.com/rrutkows/aoc_py/blob/main/2026/d11.py
"""
