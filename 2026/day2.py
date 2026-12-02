from collections import defaultdict

inp = "goobbvvbgrgbgvgbgbgrvvvbborbooorvgobgvvvrrbvrbgoogvrggoggboogvroggvbvvgbgrbgvoovgvvrbogvbbobgovbbgbvbgovgbobbgbvgobgbgggbbbgvggbrrvboggggrrrrbvvrrgbbovgvobogboggggbogvvoovbrvbbgvoovobogovbrbrbovggrgrrvgvvbgrvrvrgrrvbrogvbrggoovobrgbvbbgbbvogbbrvvbgbbbgvggbogvobgovgorogovvgorvgbrogbrbbvoobgrovboogovbbgoggrogovgbgrbgvbgrbgovbbvvovbborboogbrvorgoogvogbbvogbvvbbbbggggbbobgvrvoorbrgvgbgbbvogrbogbovrvobvvvvbbgbvbbvogobgrobvvbgbbrbbvvbggogbbbbrrrbbvgrgbgvrbrbrorvogggogvbboggrbrovbgrbrroobooogbvgvggbovgogbggrvovrggrgogbgbovbbgbogvgbrbbvvorgboobgbvorrbvvgbobbggbgovgboogorbobogorbobovgobgbovvbobbbbvvoovvgoogbbroggvgbobbogggvgvggogrgboobvgggborvbbgvgbgoobbgborvbgvogvoobovovogbvovvoobbvvbbvvobgooobvgggovgogggvvgbbvgrrobrboovrbggobooovrogbbrvbbrbvrovgvvrggogrbbbbrbrobvovovvrovvgrgggvrogovbgggovboobgvbgvbvrvovrbgbobbvrgbvggvrvggvgvbbogoroogbvvbbgbborvgrgbbroboobobobbggvvobrggbvvorggbrbgrrgbbbrrbbgrbbvvgrvvrbbgrbrgbrbrbrbvgro"
p1 = 0
p2 = 0

x = ["r", "o", "y", "g", "b", "v"]

def get_dist(a, b):
    if a == b:
        return len(x)
    pos1 = x.index(a)
    pos2 = x.index(b)
    if pos1 < pos2:
        return pos2 - pos1
    return pos2 + len(x) - pos1

#PART 1
cur = "r"
for i in inp:
   p1 += get_dist(cur, i)
   cur = i

print(p1)

# PART 2
cur = "r"
to_subtract = ""
d = defaultdict(int)

for i in inp:
    d[i] += 1

while True:
    best_dist = 0
    still_has = False
    for i in d.keys():
        if d[i] > 0:
            still_has = True
            dist = get_dist(cur, i)
            if dist > best_dist:
                best_dist = dist
                to_subtract = i
    p2 += best_dist
    cur = to_subtract
    d[to_subtract] -= 1
    if not still_has:
        break

print(p2)
