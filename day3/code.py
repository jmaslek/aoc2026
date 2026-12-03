from pathlib import Path
# How many squares in input

# Part 1
"""This map has one square:"""

s = """#...#
.....
.....
.....
#...#
"""

def grid2list(grid):
    # Make list of lists
    rows = [list(s1) for s1 in grid.split("\n") if s1]
    return rows

def squares(grid):
    rows = grid2list(grid)
    width = len(rows[0])
    height = len(rows)
    potential_coords = []
    count = 0
    for ridx, row in enumerate(rows):
        for cidx, col in enumerate(row):
            if col == "#": # Potential anchor
                for delta, remaining in enumerate(row[cidx+1:],1):
                    if remaining == "#":
                        if ridx + delta < height and cidx + delta < width:
                            # If we have another # after, that could be a candidate spot meaning we know where all 4 # would have to be
                            potential_coords.append((ridx, ridx + delta, cidx, cidx+delta ) )

    # Now validate our coords
    for coords in potential_coords:
        # Each coord is (row0, row1, col0, col1) so check each is a #
        # row, col is rows[row][col]
        row0, row1, col0, col1 = coords
        needed_points = rows[row0][col0], rows[row0][col1], rows[row1][col0], rows[row1][col1]
        if all([n == '#' for n in needed_points]):
            count += 1

    return count


# test2="""#####
# #####
# #####
# #####
# #####"""
# print(squares(test2))

part1in = Path("input.txt").read_text()
print(f"Part 1: {squares(part1in)}")

# Part 2 - allow rotation

# this has one tree
rotate_test = """....#..
.......
#......
.......
......#
.......
..#...."""

def rotated_squares(grid):
    rows = grid2list(grid)
    count = 0
    # find all (y, x) locations of # as a complex number
    trees = set()
    for ridx, row in enumerate(rows):
        for cidx, col in enumerate(row):
            if col == '#':
                trees.add(ridx + cidx*1j)
    # Loop through tree pairs.  See if rotated points are in there
    for tree1 in trees:
        for tree2 in trees:
            if tree1 == tree2:
                continue
            # Need to rotate the delta to see if there are trees a the 4 corners
            turn = (tree2-tree1) * 1j
            if tree1 + turn in trees and tree2 + turn in trees:
                count+=1
    # this actually counts all 4 possiblilities so divide by 4
    return count // 4


print(f"Part 2: {rotated_squares(part1in)}")
