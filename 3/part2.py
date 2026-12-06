
from AoC_tools import aoc26 as aoc


s = aoc.start()
infile = "testinput.txt"
#infile = "input.txt"

with open(infile) as f:
    data = f.read().split("\n")

def find_squares(data, pos, size):
    r,c = pos
    scount = 0
    for i in range(size):
        try:

            if (data[r][c] == "#" and data[r + i][c + size - i] == "#" and data[r + size][c - 2*i + size] == "#"
                    and data[r + size - i][c - i] == "#"):
                if all(x >= 0 for x in [r,c, r+i, c+size-i, r+size, c-2*i + size, r+size-i, c-i]):
                    scount += 1
        except IndexError:
            pass
    return scount

square_count = 0

width = len(data[0])

for r in range(width-1):
    for c in range(width-1):
        if data[r][c] == "#":
            for size in range(1, width):
                square_count += find_squares(data, (r,c), size)

aoc.check_result(infile, square_count, 196, 1115, s)
