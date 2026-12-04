from aoc import input_as_lines, print_matrix

inp = input_as_lines("day3.txt")

N = []
for line in inp:
    N.append([x for x in line])

ROWS = len(N)
COLS = len(N[0])
m = [(-1, 0), (0, -1), (1, 0), (0, 1), (-1, -1), (-1, 1), (1,-1), (1, 1)]
moves = [(1,1), (0, 1), (1, 0)]

p1 = 0

for row in range(ROWS):
    for col in range(COLS):
        if N[row][col] == "#":
            rr = row
            cc = col
            dist = 1
            found = 0
            while row + dist < ROWS and col + dist < COLS:
                for move in moves:
                    rr = row + (move[0] * dist)
                    cc = col + (move[1] * dist)
                    print(f"from {row},{col}, testing {rr}, {cc} for distance {dist} ")
                    if rr >= 0 and cc >= 0 and rr < ROWS and cc < COLS:
                        if N[rr][cc] == "#":
                            found += 1
                            print(f"found from {row},{col}, on {rr}, {cc}")
                if found == 3:
                    print(f"found square from {row},{col}, distance: {dist}")
                    print("\n")
                    p1 += 1
                found = 0
                dist += 1


print(p1)

p2 = 0