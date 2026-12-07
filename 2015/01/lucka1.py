FILENAME = "2015/01/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()[0].strip()

floor = 0
basementCharacter = -1
for i, parent in enumerate(INPUT):
    if parent == '(':
        floor += 1
    else:
        floor -= 1
    if floor == -1 and basementCharacter == -1:
        basementCharacter = i+1


print(f"Part 1: {floor}")
print(f"Part 2: {basementCharacter}")