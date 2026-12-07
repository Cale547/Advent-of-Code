FILENAME = "2015/03/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()[0].strip()


(x,y) = (0,0)
houses = set([(x,y)])
for direction in INPUT:
    match direction:
        case '^':
            y += 1
        case '>':
            x += 1
        case 'v':
            y -= 1
        case '<':
            x -= 1
    if (x,y) not in houses:
        houses.add((x,y))
print(f"Part 1: {len(houses)}")