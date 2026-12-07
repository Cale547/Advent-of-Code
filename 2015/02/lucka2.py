FILENAME = "2015/02/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()


sqft = 0
ribbon = 0
for present in INPUT:
    present = present.strip()
    mått = [int(num) for num in present.split('x')]
    mått = sorted(mått)
    
    sqft += 3*mått[0]*mått[1] + 2*mått[0]*mått[2] + 2*mått[1]*mått[2]
    ribbon += mått[0]*mått[1]*mått[2] + 2*mått[0] + 2*mått[1]

print(f"Part 1: {sqft}")
print(f"Part 2: {ribbon}")