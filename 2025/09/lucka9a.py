FILENAME = "2025/09/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()

max_x = -1
min_x = 99999999999999999999

max_y = -1
min_y = 99999999999999999999


red_tiles = []
for row in INPUT:
    row = row.strip()
    x = int(row.split(',')[0])
    y = int(row.split(',')[1])

    if x > max_x:
        max_x = x
    if x < min_x:
        min_x = x

    if y > max_y:
        max_y = y
    if y < min_y:
        min_y = y
    red_tiles.append((x,y))

print(f"max_x:{max_x}")
print(f"min_x:{min_x}")
print(f"max_y:{max_y}")
print(f"min_y:{min_y}")


max_area = 0
for i,r1 in enumerate(red_tiles):
    for r2 in red_tiles[i:]:
        area = abs(r1[0]-r2[0]+1)*abs(r1[1]-r2[1]+1)
        if area > max_area:
            max_area = area

print(f"Maximum area with two red tiles as corners is {max_area} area units")
