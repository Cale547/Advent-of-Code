FILENAME = "2026/02/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()[0].strip()

def walking_simulator(waypoints, instructions):
    total_distance = 0
    current_position = 'r'
    for instruction in instructions:
        start = waypoints.index(current_position)
        stop = waypoints.index(instruction)
        if stop > start:
            total_distance += stop - start
            
        else:
            total_distance += 6 - (start-stop)
        
        current_position = instruction
    return total_distance


# Print number of occurrences of every instruction
# print(f"r: {INPUT.count("r")}")
# print(f"o: {INPUT.count("o")}")
# print(f"y: {INPUT.count("y")}")
# print(f"g: {INPUT.count("g")}")
# print(f"b: {INPUT.count("b")}")
# print(f"v: {INPUT.count("v")}")

# Take a Big Walk™
total_distance = 0
total_distance += INPUT.count("r")*6 # As many big leaps as possible
total_distance += 5 # First transition from r to v
total_distance += (INPUT.count("v")-1)*6
total_distance += 4 # First transition from v to g (since b does not occur in the input, sneaky!)
total_distance += (INPUT.count("g")-1)*6
total_distance += 5 # First transition from g to y
total_distance += (INPUT.count("y")-1)*6
total_distance += 5 # First t from y to o
total_distance += (INPUT.count("o")-1)*6

print(f"The robot has traveled a total distance of {total_distance}")

# Alternative solution
waypoints = "roygbv" # repeated

optimal_route = "rvbgyo"
INPUT = "".join(sorted(INPUT, key = lambda x: optimal_route.index(x)))

print(f"Doing part 1 with rearranged instructions: {walking_simulator(waypoints, INPUT)}")