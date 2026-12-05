from itertools import product

def oct(screen: str) -> str:
    number = int(screen)

    if number == 0:
        return "0"
    
    result: list[int] = list()

    while number != 0:
        result.append(number % 8)
        number = number // 8

    return "".join(reversed(list(map(str, result))))

def mult(screen: str, button: str) -> str:
    return str(int(screen) * int(button[2:-1]))

def div(screen: str, button: str) -> str:
    return str(int(screen) // int(button[2:-1]))

def xchg(screen: str, button: str) -> str:
    before, after = button[1:-1].split("->")
    return screen.replace(before, after)

def bksp(screen: str) -> str:
    return screen[:-1]

def push(screen: str, button: str) -> str:
    return screen + button[1:-1]

def press_button(screen: str, button: str) -> str:
    if "*" in button:
        screen = mult(screen, button)
    elif "/" in button:
        screen = div(screen, button)
    elif "->" in button:
        screen = xchg(screen, button)
    elif "oct" in button:
        screen = oct(screen)
    elif "bksp" in button:
        screen = bksp(screen)
    else:
        screen = push(screen, button)
    if screen == "":
        screen = "0"
    return screen

def f_part1(ops):
    s = set()
    
    for op, op1, op2 in product(ops, ops, ops):
# for op1 in ops:
    # for op2 in ops:
        l = "0"
        l = press_button(l, op)
        if l == "":
            l = "0"
        s.add(int(l))
        l = press_button(l, op1)
        if l == "":
            l = "0"
        s.add(int(l))
        l = press_button(l, op2)
        if l == "":
            l = "0"
        s.add(int(l))

    return sum(s)

if __name__ == "__main__":
    import os
    __location__ = os.path.realpath(
    os.path.join(os.getcwd(), os.path.dirname(__file__)))
    data = open(os.path.join(__location__, "input.txt"), "r").read()

    part1 = 0

    buttons = list(data.split())
    distinct = {0}

    for button1, button2, button3 in product(buttons, buttons, buttons):
        screen = press_button("0", button1)
        distinct.add(int(screen))
        screen = press_button(screen, button2)
        distinct.add(int(screen))
        screen = press_button(screen, button3)
        distinct.add(int(screen))

    part1 = sum(map(int, distinct))
    stack = list(map(str, distinct))

    while len(stack):
        screen = stack.pop()

        for button in buttons:
            updated_screen = press_button(screen, button)

            if int(updated_screen) > 9999:
                continue

            if int(updated_screen) not in distinct:
                stack.append(updated_screen)
                distinct.add(int(updated_screen))

    print("Part 1:", part1)
    print("Part 2:", sum(map(int, distinct)))