from pathlib import Path
# Fancy microwave - what numbers can we get to

test = "[9] [*9] [/2] [1->9] [oct] [bksp]"


def press(value, button):
    # Just do everything as strings and ints
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        return value // 10
    if button[0] == "*":
        return value * int(button[1:])
    if button[0] == "/":
        return value // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))
    # Otherwise its appending.  int() takes care of the 0 getting replaced
    return int(str(value) + button)


def get_buttons(text):
    return [b.strip("[]") for b in text.split()]


def part1(text, presses=3):
    buttons = get_buttons(text)
    seen = {0}
    current = {0}
    for _ in range(presses):
        current = {press(v, b) for v in current for b in buttons}
        seen |= current
    return sum(seen)


def part2(text):
    # Screen only has 4 digits so there are only 10000 options, just keep going until nothing new shows up
    buttons = get_buttons(text)
    seen = {0}
    todo = [0]
    while todo:
        value = todo.pop()
        for b in buttons:
            new = press(value, b)
            # too big means button does nothing, so we can skip it
            if new < 10000 and new not in seen:
                seen.add(new)
                todo.append(new)
    return sum(seen)


print("testing")
print(part1(test), 4268)
print(part2(test), 35332647)

inputs = Path("input.txt").read_text()
print(f"Part 1: {part1(inputs)}")
print(f"Part 2: {part2(inputs)}")
