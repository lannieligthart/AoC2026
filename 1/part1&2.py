
from AoC_tools import aoc26 as aoc
from collections import defaultdict
import math

s = aoc.start()
#infile = "testinput.txt"
infile = "input.txt"

with open(infile) as f:
    data = f.read().split("\n")
data = [int(d) for d in data]

def get_result(part):
    counts = defaultdict(int)
    for d in data:
        counts[d] += 1

    frequencies = list(counts.values())
    if part == 1:
        frequencies.sort(reverse=True)
        top3 = sorted(counts.items(), key=lambda item: item[1], reverse=True)[:3]
    else:
        frequencies.sort(reverse=False)
        top3 = sorted(counts.items(), key=lambda item: item[1])[:3]

    top3 = [x[0] for x in top3]
    return math.prod(top3)

# part1
result = get_result(1)
aoc.check_result(infile, result, 186276, 122120325, s)

# part2
result = get_result(2)
aoc.check_result(infile, result, 193050, 134809948, s)

