FILENAME = "2026/03/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()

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
mapSize = len(INPUT)
for y, row in enumerate(INPUT):
    row = row.strip()
    for x, col in enumerate(row):
        #print(f"{x}-{y}-{col}")
        if col == '#':
            coords.add((x,y))

# Map size is n*n
# After n shifts, the square looks the same again
#print(mapSize)



# Find two opposing corners and check whether the other two exist
nSquares = 0
squareCoords = set()
for i, tree1 in enumerate(coords):
    for tree2 in coords:
        # Opposing corners
        x1r,y1r = tree1[0],tree1[1]
        x2r,y2r = tree2[0],tree2[1]

        # Try rotating the corners back
        for i in range(mapSize-1):
            x1,y1 = x1r-i, y1r
            x2,y2 = x2r+i, y2r


            # To avoid double counting, only count the square if tree2 have the larger coordinates
            # Skip corners that have different xDiff and yDiff
            if x2r < x1r or y2r < y1r or abs(x2-x1) != abs(y2-y1) or x1==x2 or y1==y2:
                continue
            if (x1,y2-i) in coords and (x2,y1+i) in coords and (x1r,y1r,x2r,y2r) not in squareCoords:
                nSquares += 1
                squareCoords.add((x1r,y1r,x2r,y2r))
                #printsquare(x1r,y1r,x2r,y2r,x1,y2-i,x2,y1+i,mapSize)
                #print(f"opp1={x1r},{y1r}; opp2={x2r},{y2r}; cs1={x2,y1+i}; cs2={x1,y2-i}\n")
                #print(x1,y1,x2,y2)
                

print(f"There are {nSquares} squares in this here forest")

