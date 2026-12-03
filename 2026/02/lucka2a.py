FILENAME = "2026/02/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()[0].strip()

waypoints = "roygbv" # repeated



# Take a walk
total_distance = 0
current_position = 'r'
for instruction in INPUT:
    start = waypoints.index(current_position)
    stop = waypoints.index(instruction)
    if stop > start:
        total_distance += stop - start
        
    else:
        total_distance += 6 - (start-stop)
    
    current_position = instruction

print(f"The robot has traveled a total distance of {total_distance}")