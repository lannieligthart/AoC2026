
from AoC_tools import aoc26 as aoc
import re
from math import floor

s = aoc.start()
infile = "testinput.txt"
infile = "input.txt"

with open(infile) as f:
    data = f.read().split(" ")

buttons = []
for d in data:
    d = d.replace("[", "")
    d = d.replace("]", "")
    buttons.append(d)


result = 0

def append_number(result, number):
    return int(str(result) + str(number))

def append_number(current_number, number):
    return int(str(current_number) + str(number))

def process(buttons, current_number):
    old_number = current_number

    for button in buttons:

        if re.search("^[0-9]{1}$", button):
            number = button[0]
            current_number = append_number(current_number, number)

        elif re.search(r"\*[0-9]{1}", button):
            number = int(button[1])
            current_number = current_number * number

        elif re.search(r"\/[0-9]{1}", button):
            number = int(button[1])
            current_number = floor(current_number / number)

        elif re.search("[0-9]->[0-9]", button):
            number1 = button[0]
            number2 = button[3]
            current_number = int(str(current_number).replace(number1, number2))

        elif button == 'oct':
            current_number = int(oct(current_number).replace('0o', ''))

        elif button == 'bksp':
            tmp = str(current_number)[0:-1]
            if len(tmp) > 0:
                current_number = int(tmp)
            elif len(tmp) == 0:
                current_number = 0

    # ignore button's modification if outcome > 4 digits
    if current_number < 10000:
        return current_number
    else:
        return old_number

# start with number 0, try all buttons and see what new outcomes this produces.
# take the new outcomes and test all buttons again. Rinse and repeat until no new outcomes are found anymore.

outcomes = set({0})
new_outcomes = outcomes.copy()

# initialize the first button sets list (with only single buttons)
while len(new_outcomes) > 0:
    # copy the list of already found outcomes
    outcomes_copy = outcomes.copy()
    # loop through the list of new outcomes
    for o in new_outcomes:
        for i in range(len(buttons)):
            current_button = buttons[i]
            outcome = process([current_button], o)
            # add outcome to the set (which does not change if the outcome was already known)
            outcomes_copy.add(outcome)
    # check which outcomes were new, these have to be evaluated in the next round. If there are none, the loop exits.
    new_outcomes = outcomes_copy - outcomes
    outcomes = outcomes_copy.copy()

# sum the outcomes
result = sum(outcomes)

aoc.check_result(infile, result, 35332647, 43595896, s)
