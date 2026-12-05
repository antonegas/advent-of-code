def find_required_instructions(barcode: str) -> int:
    for length in range(1, len(barcode) + 1):
        instructions = list(barcode)[:length]
        found: bool = True

        for program_counter, color in enumerate(barcode[length:], length):
            if color == "?":
                continue

            instruction = instructions[program_counter % length]

            if instruction == "?":
                instructions[program_counter % length] = color
            elif instruction != color:
                found = False
                break

        if found:
            return length
    return 0


if __name__ == "__main__":
    import os
    __location__ = os.path.realpath(
    os.path.join(os.getcwd(), os.path.dirname(__file__)))
    barcodes = open(os.path.join(__location__, "input.txt"), "r").read().splitlines()
    
    long_barcode = "".join(barcodes)

    print("Part 1:", sum([find_required_instructions(barcode) for barcode in barcodes]))
    print("Part 2:", find_required_instructions(long_barcode))