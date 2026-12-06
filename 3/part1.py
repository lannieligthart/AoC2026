
from AoC_tools import aoc26 as aoc


s = aoc.start()
infile = "testinput.txt"
#infile = "input.txt"

with open(infile) as f:
    data = f.read().split("\n")

def find_square(data, pos, size):
    r,c = pos
    if (data[r][c] == "#" and data[r+size][c] == "#"
        and data[r][c+size] == "#"
        and data[r+size][c+size] == "#"):
            return True
    else:
        return False

square_count = 0

width = len(data[0])

for r in range(width-1):
    for c in range(width-1):
        if data[r][c] == "#":
            for size in range(1, width-max(r, c)):
                if find_square(data, (r,c), size):
                    square_count += 1

aoc.check_result(infile, square_count, 91, 290, s)

