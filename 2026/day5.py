from itertools import product

from aoc import input_as_lines

inp = input_as_lines("day5.txt")

def calc(buttons, is_p2=False, screen=0):
    for b in buttons:
        mem = screen
        if b.startswith("*"):
            screen *= int(b.replace("*",""))
        elif b.startswith("/"):
            screen //= int(b.replace("/",""))
        elif b.isdigit():
            screen = int(str(screen) + b)
        elif "->" in b:
            f = b.split("->")[0]
            t = b.split("->")[1]
            screen = int(str(screen).replace(f, t))
        elif b == "oct":
            screen = int('%o' % int(screen))
        elif b == "bksp":
            screen = screen // 10
        if is_p2 and len(str(screen)) > 4:
            screen = mem
    return screen

inp = inp[0].replace("[","").replace("]","").split()
print(inp)

p1 = set()
for i in range(4):
    for bb in product(inp, repeat=i):
        c = calc(bb)
        p1.add(c)

print(sum(p1))


reached = {0}       
to_explore = [0]     

while to_explore:
    number = to_explore.pop()

    for button in inp:
        result = calc([button], True, number)

        if result not in reached:
            reached.add(result)
            to_explore.append(result)

print(sum(reached))