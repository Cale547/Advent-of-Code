import re

# [A]
def append(display:int, n:int):
    if display == 0:
        return n
    else:
        return int(str(display)+str(n))

# [*A]
def multiply(display:int, n:int):
    return display*n

# [/A]
def divide(display:int, n:int):
    return display // n

# [A->B]
def replace(display:int, find:int, replace:int):
    display_str = str(display)
    new_str = ""
    for i in range(len(display_str)):
        if display_str[i] == str(find):
            new_str += str(replace)
        else:
            new_str += display_str[i]
    return int(new_str)

# [oct]
def octal(display:int):
    return int(oct(display)[2:])

# [bksp]
def backspace(display:int):
    if len(str(display)) == 1:
        return 0
    else:
        return int(str(display)[:-1])


def button_lookup(display:int, button:str, debug_prints=False):
    if "*" in button:
        n = int(button[-1])
        if debug_prints:
            print(f"Multiply {display}, {n}")
        return multiply(display, n)
    
    elif "/" in button:
        n = int(button[-1])
        if debug_prints:
            print(f"Divide {display}, {n}")
        return divide(display, n)
    
    elif "->" in button:
        findNum = int(button[0])
        replaceNum = int(button[-1])
        if debug_prints:
            print(f"Replace {display}, {findNum}, {replaceNum}")
        return replace(display, findNum, replaceNum)
    
    elif button == "oct":
        if debug_prints:
            print(f"Octal {display}")
        return octal(display)
    
    elif button == "bksp":
        if debug_prints:
            print(f"Backspace {display}")
        return backspace(display)
    
    else:
        n = int(button)
        if debug_prints:
            print(f"Append {display}, {n}")
        return append(display, n)

FILENAME = "2026/05/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()[0].strip()


buttons = []
regex_buttons = re.findall("\[.+?\]", INPUT)
for b in regex_buttons:
    buttons.append(b[1:-1])


unique_numbers = set()
nButtons = len(buttons) #6 ex - 9 input
for i in range(nButtons):
    for j in range(nButtons):
        for k in range(nButtons):
            display = 0
            display = button_lookup(display, buttons[i], False)
            display = button_lookup(display, buttons[j], False)
            display = button_lookup(display, buttons[k], False)
            if display not in unique_numbers:
                unique_numbers.add(display)

print(f"The sum of unique numbers reachable in at most 3 button presses is {sum(unique_numbers)}")

# If you want to see all the numbers, they are here
#print(sorted(unique_numbers))