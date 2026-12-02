FILENAME = "2026/02/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()[0].strip()

waypoints = "roygbv" # repeated

# Lookup dict
color_to_int = {}
color_to_int["r"] = 0
color_to_int["o"] = 1
color_to_int["y"] = 2
color_to_int["g"] = 3
color_to_int["b"] = 4
color_to_int["v"] = 5

# Take a walk
total_distance = 0
current_position = 'r'
for instruction in INPUT:
    start = color_to_int[current_position]
    stop = color_to_int[instruction]
    if stop > start:
        total_distance += stop - start
        
    else:
        total_distance += 6 - (start-stop)
    
    current_position = instruction

print(f"The robot has traveled a total distance of {total_distance}")