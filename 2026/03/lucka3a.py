FILENAME = "2026/03/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()
mapSize = len(INPUT)

def printsquare(x1,y1,x2,y2,x3,y3,x4,y4,mapSize):
    fullstring = ""
    for i in range(mapSize):
        currentrow = ""
        for j in range(mapSize):
            if (i,j) == (y1,x1) or (i,j) == (y2,x2) or (i,j) == (y3,x3) or (i,j) == (y4,x4):
                currentrow += "#"
            else:
                currentrow += "."
        fullstring += currentrow+"\n"
    print(fullstring)

# Record coordinates of all trees
coords = set()
for y, row in enumerate(INPUT):
    row = row.strip()
    for x, col in enumerate(row):
        #print(f"{x}-{y}-{col}")
        if col == '#':
            coords.add((x,y))

# Expand outwards in all directions at the same time, looking for the remaining three corners of the square
nSquares = 0
for i, tree1 in enumerate(coords):
    x1,y1 = tree1[0],tree1[1]

    for i in range(1,mapSize):
        if (x1+i,y1) in coords and (x1,y1+i) in coords and (x1+i,y1+i) in coords:            
            nSquares += 1

print(f"There are {nSquares} squares in this here forest")