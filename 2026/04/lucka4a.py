import textwrap

FILENAME = "2026/04/input.txt"
with open(FILENAME, encoding="UTF8") as f:
    INPUT = f.readlines()

total_instruction = 0
for barcode in INPUT:
    barcode = barcode.strip()
    barcodeLength = len(barcode)

    # Start trying different instruction lengths, starting from best possible (1) and ending at worst possible (length of barcode)
    for instructionLength in range(1, barcodeLength+1):
        # Pad barcode with wildcards to make it divisible into instructionLength number of segments
        while len(barcode) % instructionLength != 0:
            barcode += "?"

        # Break barcode down into segments that the instruction will repeat over
        barcode_segments = textwrap.wrap(barcode, instructionLength)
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
            #print(f"{''.join(possible_instruction)} with length {instructionLength} works for {barcode}")
            total_instruction += instructionLength
            break

print(f"Sum of shortest possible instructions is {total_instruction}")