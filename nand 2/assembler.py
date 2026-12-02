import sys
import re
from pathlib import Path

K = 51

COMP = {
    "0":"0101010", "1":"0111111", "-1":"0111010",
    "D":"0001100", "A":"0110000", "!D":"0001101", "!A":"0110001",
    "-D":"0001111", "-A":"0110011", "D+1":"0011111", "A+1":"0110111",
    "D-1":"0001110", "A-1":"0110010", "D+A":"0000010", "D-A":"0010011",
    "A-D":"0000111", "D&A":"0000000", "D|A":"0010101",
    "M":"1110000", "!M":"1110001", "-M":"1110011", "M+1":"1110111",
    "M-1":"1110010", "D+M":"1000010", "D-M":"1010011", "M-D":"1000111",
    "D&M":"1000000", "D|M":"1010101"
}
DEST = {"":"000", "M":"001", "D":"010", "MD":"011",
        "A":"100", "AM":"101", "AD":"110", "AMD":"111"}
JUMP = {"":"000", "JGT":"001", "JEQ":"010", "JGE":"011",
        "JLT":"100", "JNE":"101", "JLE":"110", "JMP":"111"}

PREDEFINED = {
    "SP":0, "LCL":1, "ARG":2, "THIS":3, "THAT":4,
    **{f"R{i}":i for i in range(16)},
    "SCREEN":16384, "KBD":24576
}

def assemble(source_path, k_value=K):
    lines = Path(source_path).read_text(encoding="utf-8").splitlines()
    symbols = dict(PREDEFINED)
    instructions = []
    rom = 0

    # Pass 1: remove comments and blank lines; collect labels.
    for line_number, line in enumerate(lines, 1):
        code = line.split("//", 1)[0].strip()
        if not code:
            continue
        if code.startswith("(") and code.endswith(")"):
            label = code[1:-1].strip()
            if not re.fullmatch(r"[A-Za-z_.$:][\w.$:]*", label):
                raise ValueError(f"Invalid label on line {line_number}: {label}")
            if label in symbols and k_value % 3 == 2:
                print(f"Warning: duplicate label ({label}) at ROM {rom}")
            symbols[label] = rom
        else:
            instructions.append((line_number, code))
            rom += 1

    # Pass 2: encode A- and C-instructions.
    next_variable = 16
    output = []
    for line_number, code in instructions:
        if code.startswith("@"):
            symbol = code[1:].strip()
            if symbol.isdigit():
                value = int(symbol)
            else:
                if symbol not in symbols:
                    symbols[symbol] = next_variable
                    next_variable += 1
                value = symbols[symbol]
            if not 0 <= value <= 32767:
                raise ValueError(f"A-instruction value out of range on line {line_number}")
            output.append(format(value, "016b"))
        else:
            command = code.replace(" ", "")
            if command.count(";") > 1 or command.count("=") > 1:
                raise ValueError(f"Invalid C-instruction on line {line_number}: {code}")
            if "=" in command:
                dest, rest = command.split("=", 1)
            else:
                dest, rest = "", command
            if ";" in rest:
                comp, jump = rest.split(";", 1)
            else:
                comp, jump = rest, ""
            if dest not in DEST or comp not in COMP or jump not in JUMP:
                raise ValueError(f"Unknown C-instruction on line {line_number}: {code}")
            output.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])

    out_path = Path(source_path).with_suffix(".hack")
    out_path.write_text("\n".join(output) + "\n", encoding="utf-8")
    print(f"Assembly successful: {out_path.name}")
    print(f"Instructions: {len(output)}")
    print(f"K = {k_value}")
    return out_path

if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        print("Usage: python assembler.py Box.asm [K]")
        raise SystemExit(1)
    k = int(sys.argv[2]) if len(sys.argv) == 3 else K
    assemble(sys.argv[1], k)
