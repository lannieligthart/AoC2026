
from AoC_tools import aoc26 as aoc
import re
from math import floor
import itertools

s = aoc.start()
infile = "testinput.txt"
#infile = "input.txt"

with open(infile) as f:
    data = f.read().split(" ")

buttons = []
for d in data:
    d = d.replace("[", "")
    d = d.replace("]", "")
    buttons.append(d)

print(buttons)

result = 0

def append_number(current_number, number):
    return int(str(current_number) + str(number))

def process(buttons, current_number):

    for button in buttons:

        if re.search("^[0-9]{1}$", button):
            number = button[0]
            print(f"append {number}")
            current_number = append_number(current_number, number)
            print(current_number)

        elif re.search(r"\*[0-9]{1}", button):
            number = int(button[1])
            print(f"multiply by {number}")
            current_number = current_number * number
            print(current_number)

        elif re.search(r"\/[0-9]{1}", button):
            number = int(button[1])
            print(f"divide by {number}")
            current_number = floor(current_number / number)
            print(current_number)

        elif re.search("[0-9]->[0-9]", button):
            number1 = button[0]
            number2 = button[3]
            print(f"replace {number1} by {number2}")
            current_number = int(str(current_number).replace(number1, number2))
            print(current_number)

        elif button == 'oct':
            current_number = int(oct(current_number).replace('0o', ''))
            print(current_number)

        elif button == 'bksp':
            tmp = str(current_number)[0:-1]
            if len(tmp) > 0:
                current_number = int(tmp)
            elif len(tmp) == 0:
                current_number = 0
            print(f"removing last digit")
            print(current_number)

    #print(f"Final result: {result}")
    return current_number

button_combos = list(itertools.product(buttons, repeat=1))
button_duos = list(itertools.product(buttons, repeat=2))
button_trios = list(itertools.product(buttons, repeat=3))
button_combos.extend(button_duos)
button_combos.extend(button_trios)
button_combos = [list(b) for b in button_combos]

outcomes = set()

for combo in button_combos:
    tmp = process(buttons=combo, current_number=0)
    outcomes.add(tmp)

outcomes = list(outcomes)
outcomes.sort()

result = sum(outcomes)

aoc.check_result(infile, result, 4268, 22118, s)
