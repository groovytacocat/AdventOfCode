import re
from itertools import product
from collections import deque


def handle_oct(value):
    return int(format(value, "o"))


def handle_bksp(value):
    return value // 10


def handle_digit(value, match):
    return value * 10 + int(match.group(1))


def handle_mult(value, match):
    return value * int(match.group(1))


def handle_div(value, match):
    return value // int(match.group(1))


def handle_convert(value, match):
    return int(str(value).replace(match.group(1), match.group(2)))


EXACT_DISPATCH = {"oct": handle_oct, "bksp": handle_bksp}

REGEX_DISPATCH = [
    (re.compile(r"^(\d)$"), handle_digit),
    (re.compile(r"^\*(\d)$"), handle_mult),
    (re.compile(r"^/(\d)"), handle_div),
    (re.compile(r"^(\d)->(\d)$"), handle_convert),
]


def dispatch(value, button):
    if handler := EXACT_DISPATCH.get(button):
        return handler(value)

    for pattern, handler in REGEX_DISPATCH:
        if match := pattern.match(button):
            return handler(value, match)
    raise ValueError()


with open("input.txt", "r") as f:
    buttons = re.findall(r"\[(.*?)\]", f.read().strip())
    perms = [perm for i in range(1, 4) for perm in product(buttons, repeat=i)]
    nums = set()
    for perm in perms:
        value = 0
        for button in perm:
            value = dispatch(value, button)
        nums.add(value)
    print(f"Part 1: {sum(nums)}")
    visited = {0}
    frontier = deque([0])

    while frontier:
        cur = frontier.popleft()
        for button in buttons:
            potential = dispatch(cur, button)
            if potential < 10_000 and potential not in visited:
                visited.add(potential)
                frontier.append(potential)
    print(f"Part 2: {sum(visited)}")
