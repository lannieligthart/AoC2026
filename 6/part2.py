
from AoC_tools import aoc26 as aoc

s = aoc.start()
infile = "testinput.txt"
infile = "input.txt"

with open(infile) as f:
    data = f.read().split("\n")

class Light:

    def __init__(self, name, connections, pos=None):
        self.name = name
        self.connections = connections
        self.pos = pos

    def __str__(self):
        return (f"""Light number: {self.name}
N connections: {self.n_conn}
Connections with: {self.connections}
Coordinates: {self.pos})
""")

    @property
    def n_conn(self):
        return len(self.connections)


# create a dict with Light objects.

lights = dict()

for d in data:
    light_name, conn = d.split("-")
    conn = conn.split(",")
    light_name = int(light_name)
    conn = [int(c) for c in conn]
    new_light = Light(name=light_name, connections=conn)
    lights[light_name] = new_light

names = list(lights.keys())

# add missing connections
for n in names:
    l = lights[n]
    for c in l.connections:
        # add if it doesn't exist yet
        if c not in lights:
            lights[c] = Light(name=c, connections=[n])
        # check if the current light is in the connected light's connections list; if not, add it
        if n not in lights[c].connections:
            lights[c].connections.append(n)

# identify corners
corners = []
for l in lights.values():
    if l.n_conn == 2:
         corners.append(l.name)

# store all lights' coordinates in a dictionary
lights_map = dict()

# start with the first identified corner.
# actually, don't because it turns out that part 2 is easier when starting with the third one :)
lights_map[(0, 0)] = corners[2]

# a corner has 2 connections. Both of these are edges.
conn = lights[lights_map[(0,0)]].connections

# arbitrarily decide that the first connection will be the one to the right of the corner.
lights_map[(0, 1)] = conn[0]

# take a not of the previous loation
previous = corners[2]

# now start mapping the rest of the edges, clockwise.
(row, col) = (0, 1)

def add_edge(lights_map, row, col, previous, edge):
    while True:
        current = lights[lights_map[(row, col)]]
        conn = current.connections
        for nb in conn:
            nb = lights[nb]
            # ignore the one we just came from
            if nb.name == previous:
                pass
            # ignore non-edges
            elif nb.n_conn == 4:
                pass
            else:
                if edge == 1:
                    col += 1
                elif edge == 2:
                    row += 1
                elif edge == 3:
                    col -= 1
                elif edge == 4:
                    row -= 1
                lights_map[(row, col)] = nb.name
                lights[nb.name].pos = (row, col)
                previous = current.name
                # when you run into a corner, stop
                if nb.n_conn == 2:
                    return lights_map, row, col, previous
                break

# map all edges
for i in range(1,5):
    lights_map, row, col, previous = add_edge(lights_map, row, col, previous, edge=i)

# now fill in the rest of the map, starting in the top-left corner.
# there should be only one neighbour that hasn't been mapped yet, which should have the coordinates (r+1, c).
# then the next row, etc.
def fill_in(lights_map, row, col):
    current = lights_map[(row, col)]
    current = lights[current]
    for nb in current.connections:
        nb = lights[nb]
        if nb.pos is None:
            lights_map[(row+1, col)] = nb.name
            nb.pos = (row+1, col)
            return lights_map

map = aoc.Grid.from_dict(lights_map)

for row in range(map.y_max):
    for col in range(map.x_max):
        fill_in(lights_map, row, col)

result = lights_map[(map.y_max/2, map.x_max/2)]

# update map
map = aoc.Grid.from_dict(lights_map)

unmodified_2026 = lights[2026].pos

my_positions = []
for id in [1, 2, 3]:
    for pos in lights_map:
        if lights_map[pos] == id:
            my_positions.append(pos[0])
            my_positions.append(pos[1])

ex_positions = [47, 30, 29, 59, 56, 35]
difs = []
for i in range(len(my_positions)):
    difs.append(ex_positions[i] - my_positions[i])
# in correct rotation (which it happens to be already), all odd and all even positions should be the same.

result = (unmodified_2026[0] + difs[0], unmodified_2026[1] + difs[1])

aoc.check_result(infile, result, None, (45,38), s)