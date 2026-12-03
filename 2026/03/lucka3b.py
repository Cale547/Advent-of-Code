import time

startTime = time.time()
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
        if col == '#':
            coords.add((x,y))

# Expand outwards in all directions at the same time, looking for the remaining three corners of the square
nSquares = 0
progress = 0
for i, tree1 in enumerate(coords):
    newProgress = round(100*i/len(coords),1)
    if newProgress > progress:
        print(f"{newProgress}% done",end='\r')
        progress = newProgress
    
    x1,y1 = tree1[0],tree1[1]

    # Looking for non-rotated squares. Will find all 2x2 squares since they look the same rotated
    for i in range(1,mapSize):
        if (x1+i,y1) in coords and (x1,y1+i) in coords and (x1+i,y1+i) in coords:            
            nSquares += 1

    # Look for squares of sizes [3, mapSize]....
    for i in range(3,mapSize):
        # i*i square can be rotated in i-1 ways including non-rotated square which we have already checked for
        for j in range(1,i):
            c1 = (x1,y1)
            c2 = (x1+i-j, y1+j)
            c3 = (x1-j, y1+i-j)
            c4 = (x1+i-2*j, y1+i)

            if c2 in coords and c3 in coords and c4 in coords:
                nSquares += 1

    # Irregular cuck squares (3x3 in its only alternative rotation) (there is precisely one of these in my input :))
    c1 = (x1,y1)
    c2 = (x1,y1+2)
    c3 = (x1-1,y1+1)
    c4 = (x1+1,y1+1)
    if c2 in coords and c3 in coords and c4 in coords:
        nSquares += 1

# Update progress
print(f"100.0% done")

print(f"There are {nSquares} squares in this here forest")
print(f"Completed in {round(time.time()-startTime,2)} seconds")