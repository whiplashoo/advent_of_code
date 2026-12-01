from aoc import input_as_ints

inp = input_as_ints("day1.txt")
p1 = 0
p2 = 0

d = {}
#PART 1
for i in inp:
   d[i] = inp.count(i)

tops = sorted(d.items(), key= lambda x: x[1], reverse= True)
p1 =  tops[0][0] * tops[1][0] * tops[2][0]
print(p1)

p2 =  tops[-1][0] * tops[-2][0] * tops[-3][0]
# PART 2
print(p2)
