FILENAME = "2026/03/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()

# Record coordinates of all trees
coords = set()
for y, row in enumerate(INPUT):
    row = row.strip()
    for x, col in enumerate(row):
        #print(f"{x}-{y}-{col}")
        if col == '#':
            coords.add((x,y))

# Find two opposing corners and check whether the other two exist
nSquares = 0
for i, tree1 in enumerate(coords):
    for tree2 in coords:
        x1,y1 = tree1[0],tree1[1]
        x2,y2 = tree2[0],tree2[1]


        # To avoid double counting, only count the square if tree2 have the larger coordinates
        # Skip corners that have different xDiff and yDiff
        if x2 < x1 or y2 < y1 or abs(x2-x1) != abs(y2-y1) or x1==x2 or y1==y2:
            continue
        if (x1,y2) in coords and (x2,y1) in coords:
            nSquares += 1
            #print(f"{x1},{y1} - {x2},{y2}")

print(f"There are {nSquares} squares in this here forest")