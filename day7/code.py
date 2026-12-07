from pathlib import Path
test = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""".splitlines()



def part1(instructions):
    # Assume we pass a list of instructions
    # Build a dict of coords
    coords = {}
    shovel_known = False
    # Thinking - do multiple paths, first to get known positions.  We need to then do something for the other instructions
    # To see if we have already found where those live

    while "SHOVEL" not in coords:

        # Start with known values
        for instruction in instructions:
            instruction = instruction.split(" ")

            if instruction[1:3] == ["is", "at"]:
                # {} is at 'x,y'
                coords[instruction[0]] = list(map(int,instruction[-1].split(",")))

            if instruction[1:3] == ["is", "between"]:
                need_to_know = instruction[3], instruction[5]
                if all(val in coords for val in need_to_know):
                    v1 = coords[need_to_know[0]]  # [x1,y1]
                    v2 = coords[need_to_know[1]]  # [x2,y2]

                    coords[instruction[0]] = [(a + b) / 2 for a, b in zip(v1, v2)]

            if "from" in instruction:
                # (point) is +\-x, +\-y from point
                if instruction[-1] in coords:
                    to_add = instruction[2].split(",")
                    coords[instruction[0]] = [coords[instruction[-1]][0] + int(to_add[0]), int(coords[instruction[-1]][1]) + int(to_add[1])]


    return coords

print("Test")
print(list(map(int,part1(test)['SHOVEL'])))
print("Part 1")
input = Path("input.txt").read_text().splitlines()
print(list(map(int,part1(input)['SHOVEL'])))

#
# print("Part 2")
# print(list(map(int,part1(input)['X'])))
# Oh that doesnt work with just a forward pass with X

"""
Since the forward pass doesnt work, lets get cute with algebra.

We can treat each point as a set of equations and solve.  IF we know A is at x,y then we can write A_x=x, A_y=y

If we have B is +x, -y from A then B_x = A_x + x, B_y = A_y - y

Then for C is between A and B, then we basically have C = (A+B)/2

This works as long as it is solvable and our desired is not a free variable  
"""
import sympy


def part2(instructions, want="X"):
    points = {}

    def point(name):
        if name not in points:
            points[name] = sympy.symbols(f"{name}_x {name}_y")
        return points[name]

    equations = []
    for instruction in instructions:
        instruction = instruction.split(" ")
        x, y = point(instruction[0])

        if instruction[1:3] == ["is", "at"]:
            ax, ay = map(int, instruction[-1].split(","))
            equations += [x - ax, y - ay]

        if instruction[1:3] == ["is", "between"]:
            (x1, y1), (x2, y2) = point(instruction[3]), point(instruction[5])
            equations += [2 * x - x1 - x2, 2 * y - y1 - y2]

        if "from" in instruction:
            ox, oy = point(instruction[-1])
            dx, dy = map(int, instruction[2].split(","))
            equations += [x - ox - dx, y - oy - dy]

    unknowns = [s for xy in points.values() for s in xy]
    answer = dict(zip(unknowns, next(iter(sympy.linsolve(equations, unknowns)))))
    x, y = answer[points[want][0]], answer[points[want][1]]
    # If its not pinned down sympy gives back something like F_x/2 + 300 instead of a number
    assert x.is_number and y.is_number, f"{want} isnt pinned down: {x}, {y}"
    return [int(x), int(y)]


print("Test part 2")
print(part2(test, "SHOVEL"))
print("Part 2")
print(part2(input))
