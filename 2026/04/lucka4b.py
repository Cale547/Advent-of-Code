import time

startTime = time.time()

FILENAME = "2026/04/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()

# Build biggus barcodus
barcode = ""
for part in INPUT:
    barcode += part.strip()

barcodeLength = len(barcode)
# Start at 1 for authenticity, start at 1900 for solution quicker than 5 minutes...
for instructionLength in range(1900, barcodeLength+1):
    # Show progress every 100 lengths
    if instructionLength % 100 == 0:
        print(instructionLength)
    
    # Pad barcode with wildcards to make it divisible into instructionLength number of segments
    while len(barcode) % instructionLength != 0:
        barcode += "?"

    # Break barcode down into segments that the instruction will repeat over
    barcode_segments = [ barcode[i:i + instructionLength] for i in range(0, len(barcode), instructionLength)]
    possible_instruction = ["?"]*instructionLength
    
    # Is it impossible to fit this instruction over these segments?
    missionImpossible = False
    for segment in barcode_segments:
        for i,character in enumerate(segment):
            if character != "?":
                if possible_instruction[i] == "?" or possible_instruction[i] == character:
                    possible_instruction[i] = character
                else:
                    missionImpossible = True
                    break
    # If this instruction works (segments don't have differing colors at the same index), we are done
    if not missionImpossible:
        print(f"Sum of shortest possible instructions is {instructionLength}")
        print(f"Completed in {round(time.time()-startTime,2)} seconds")
        break