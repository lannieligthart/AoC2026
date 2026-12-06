
from AoC_tools import aoc26 as aoc
from math import ceil

s = aoc.start()
infile = "testinput.txt"
infile = "input.txt"

with open(infile) as f:
    data = f.read().split("\n")

data = ["".join(data)]

def compare_letters(letters):
    # takes a list and checks if everything in the list is the same, while ignoring ?
    letters = letters.replace("?", "")
    letters = list(letters)
    if len(set(letters)) <= 1:
        return True
    else:
        return False


def get_subsets(barcode, period_length):
    # bepaal aantal subsets
    n_periods = ceil(len(barcode)/period_length)
    subsets = []

    for pi in range(n_periods):
        subset = barcode[pi*period_length:pi*period_length + period_length]
        subsets.append(subset)
    return subsets


def compare_subsets(subsets):
    compatible = True
    for i in range(len(subsets[0])):
        letters = ''
        for s in subsets:
            try:
                letters += s[i]
            except IndexError:
                pass
        if not compare_letters(letters):
            compatible=False
    return compatible


result = 0
for barcode in data:
    for l in range(1, len(barcode)+1):
        subsets = get_subsets(barcode, period_length=l)
        if compare_subsets(subsets):
            print(barcode)
            print(subsets)
            print(l)
            result += l
            break

aoc.check_result(infile, result, 16, 1855, s)
