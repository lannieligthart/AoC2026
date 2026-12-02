
from AoC_tools import aoc26 as aoc

s = aoc.start()
infile = "testinput.txt"
infile = "input.txt"

with open(infile) as f:
    program = f.read()

pattern = "roygbv"

distances = {pattern[i]: pattern[i+1:]+pattern[0:i+1] for i in range(len(pattern))}

c2 = "r"
dist = 0

for char in program:
    c1 = c2
    c2 = char
    dist += distances[c1].index(c2) + 1

aoc.check_result(infile, dist, 16, 3660, s)
