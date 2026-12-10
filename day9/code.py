from pathlib import Path
input = Path("input.txt").read_text().splitlines()

test = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""".split("\n")

test_arranged = """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ""".split("\n")


costs = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
    "#": 0,
    ".": 0
}

# The - sign since we are traversing the array starting top left of index [0,0] so going up would be [-1,0] (well ignoring python subtely lol)
up = (-1,0)
down = (1,0)
left = (0,-1)
right = (0,1)

# All allowed movements
movements = {
    "F": {down, right},
    "7": {down, left},
    "L": {up, right},
    "J": {up, left},
    "|": {up, down},
    "-": {left, right},
    "#": set(),
}

directions = {up, down, left, right}


def cost(data):
    grid = [list(row) for row in data]
    return sum(
        costs.get(tile, 0) * (1 + y + 1000 * x)
        for y, row in enumerate(grid)
        for x, tile in enumerate(row)
    )

assert cost(test_arranged) == 290521


def candidates(data:list, y, x):
    height, width = len(data), len(data[0])
    required = set()
    blocked = set()

    for dy, dx in [up, down, left, right]:
        ny, nx = y+dy, x+dx
        direction = (dy, dx)
        if not (0 <= ny < height and 0 <= nx < width):
            blocked.add(direction)
            continue
        neighbor = data[ny][nx]
        if neighbor == '.':
            continue
        if neighbor == "#":
            blocked.add(direction)
            continue
        if (-dy, -dx) in movements[neighbor]:
            required.add(direction)
        else:
            blocked.add(direction)
    return [
        tile
        for tile, moves in movements.items()
        if tile != "#"
           and required <= moves
           and not blocked & moves
    ]




def part1(grid):
    data = [list(row) for row in grid]
    height, width = len(data), len(data[0])

    changed = True
    while changed:
        changed = False
        for y in range(height):
            for x in range(width):
                if data[y][x] != ".":
                    continue

                if len(new_candidates:= candidates(data, y, x)) == 1:
                    data[y][x] = new_candidates[0]
                    changed = True

    return cost(data)

print(part1(test))
print(part1(input))
