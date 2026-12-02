
from AoC_tools import aoc26 as aoc
from collections import Counter

s = aoc.start()
infile = "testinput.txt"
infile = "input.txt"

with open(infile) as f:
    program = f.read()

# keep track of color count
counts = Counter(program)

def get_farthest_color(c1):
    # bepaal de kleur die het verst weg is van c1.
    i = 1
    while True:
        c2 = distances[c1][-i]
        if counts[c2] > 0:
            counts[c2] -= 1
            return c2
        else:
            i += 1

pattern = "roygbv"
distances = {pattern[i]: pattern[i+1:]+pattern[0:i+1] for i in range(len(pattern))}

c1 = "r"
dist = 0

for _ in range(len(program)):
    c2 = get_farthest_color(c1)
    dist += distances[c1].index(c2) + 1
    c1 = c2

aoc.check_result(infile, dist, 25, 6067, s)
