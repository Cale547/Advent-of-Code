import hashlib

FILENAME = "2015/04/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()[0].strip()

# yzbqklnj = 8 characters = 64 bits
# 5 numbers

i = 0
firstFound = False
while True:
    myInput = INPUT + str(i)
    result = hashlib.md5(myInput.encode())
    if str(result.hexdigest())[0:5] == "00000" and not firstFound:
        print(f"{result.hexdigest()} - Part 1: {i}")
        firstFound = True
    if str(result.hexdigest())[0:6] == "000000":
        print(f"{result.hexdigest()} - Part 2: {i}")
        break
    i += 1