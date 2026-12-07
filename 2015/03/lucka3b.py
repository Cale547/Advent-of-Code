FILENAME = "2015/03/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()[0].strip()

(x1,y1) = (0,0)
(x2,y2) = (0,0)
houses = set([(x1,y1)])
for i,direction in enumerate(INPUT):
    match direction:
        case '^':
            if i%2==0:
                y1 += 1
            else:
                y2 += 1
        case '>':
            if i%2==0:
                x1 += 1
            else:
                x2 += 1
        case 'v':
            if i%2==0:
                y1 -= 1
            else:
                y2 -= 1
        case '<':
            if i%2==0:
                x1 -= 1
            else:
                x2 -= 1
    if (x1,y1) not in houses:
        houses.add((x1,y1))
    if (x2,y2) not in houses:
        houses.add((x2,y2))
    
print(f"Part 2: {len(houses)}")