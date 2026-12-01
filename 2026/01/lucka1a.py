FILENAME = "2026/01/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()

bigFatDict = {}
for label in INPUT:
    label = int(label.strip())
    if label in bigFatDict:
        bigFatDict[label] += 1
    else:
        bigFatDict[label] = 1

answer = 1
for i, entry in enumerate(sorted(bigFatDict, key=bigFatDict.get, reverse=True)):
    answer *= entry
    if i == 2:
        break

print(f"Product of 3 most common IDs is {answer}")