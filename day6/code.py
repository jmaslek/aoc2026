from pathlib import Path
# Untangle the light grid

test = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""


def make_graph(text):
    graph = {}
    for line in text.splitlines():
        light, others = line.split("-")
        for other in others.split(","):
            # Connections go both ways
            graph.setdefault(int(light), set()).add(int(other))
            graph.setdefault(int(other), set()).add(int(light))
    return graph


def distances(graph, start):
    dist = {start: 0}
    queue = [start]
    for light in queue:
        for nxt in graph[light]:
            if nxt not in dist:
                dist[nxt] = dist[light] + 1
                queue.append(nxt)
    return dist


def get_coords(graph):
    """
    Corners only have 2 wires.  Put one corner at (0,0) and find a corner on the same side at (0, n-1)
    Then distance from first corner = r + c and distance from second = r + (n-1-c) so we can solve for r and c
    """
    n = int(len(graph) ** 0.5)
    corners = [light for light, others in graph.items() if len(others) == 2]
    dist_a = distances(graph, corners[0])
    # the other corner on the same side is n-1 away (the far one is 2n-2)
    corner_b = [c for c in corners if dist_a[c] == n - 1][0]
    dist_b = distances(graph, corner_b)
    coords = {}
    for light in graph:
        c = (dist_a[light] - dist_b[light] + n - 1) // 2
        coords[light] = (dist_a[light] - c, c)
    return coords


def part1(text):
    # Peel off the border like an onion until only the middle light is left
    graph = make_graph(text)
    left = set(graph)
    while len(left) > 1:
        # Anything on the border is missing a neighbor (corners have 2, edges have 3)
        border = {light for light in left if len(graph[light] & left) < 4}
        left -= border
    return left.pop()


def part2(text, spot1, spot2, spot3, find=2026):
    coords = get_coords(make_graph(text))
    # Try all 8 flips/rotations until 2 and 3 line up relative to 1
    for swap in [False, True]:
        for sr in [1, -1]:
            for sc in [1, -1]:
                def move(light):
                    r = coords[light][0] - coords[1][0]
                    c = coords[light][1] - coords[1][1]
                    if swap:
                        r, c = c, r
                    return spot1[0] + sr * r, spot1[1] + sc * c

                if move(2) == spot2 and move(3) == spot3:
                    return move(find)


print("testing")
print(part1(test), 6)
print(part2(test, (11, 20), (10, 22), (12, 20), find=7), (12, 22))

inputs = Path("input.txt").read_text()
print(f"Part 1: {part1(inputs)}")
print(f"Part 2: {part2(inputs, (47, 30), (29, 59), (56, 35))}")
