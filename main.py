# main.py

from sys import argv
from code import COMP, DEST, JUMP
from symbol_table import SymbolTable
from parser import clean_line, parse_c_instruction
from errors import (
    AssemblerError,
    InvalidCompError,
    InvalidDestError,
    InvalidJumpError,
    SyntaxErrorASM,
)

def assemble(filename):
    symbols = SymbolTable()
    rom_addr = 0

    # ================= FIRST PASS =================
    with open(filename) as f:
        for line_no, raw_line in enumerate(f, start=1):
            line = clean_line(raw_line)
            if not line:
                continue

            # Label
            if line.startswith("("):
                if not line.endswith(")"):
                    raise SyntaxErrorASM(
                        "Unclosed label",
                        line_no=line_no,
                        line=raw_line
                    )
                label = line[1:-1]
                symbols.add_label(label, rom_addr)
            else:
                rom_addr += 1

    # ================= SECOND PASS =================
    binary_lines = []

    with open(filename) as f:
        for line_no, raw_line in enumerate(f, start=1):
            line = clean_line(raw_line)
            if not line:
                continue

            # Skip labels
            if line.startswith("(") and line.endswith(")"):
                continue

            # ---------- A-INSTRUCTION ----------
            if line.startswith("@"):
                symbol = line[1:]

                if not symbol:
                    raise SyntaxErrorASM(
                        "Empty A-instruction",
                        line_no=line_no,
                        line=raw_line
                    )

                if symbol.isdecimal():
                    address = int(symbol)
                    if address < 0 or address > 32767:
                        raise AssemblerError(
                            "A-instruction constant out of range",
                            line_no=line_no,
                            line=raw_line
                        )
                else:
                    address = symbols.get_address(symbol)

                binary_lines.append("0" + format(address, "015b"))
                continue

            # ---------- C-INSTRUCTION ----------
            try:
                dest, comp, jump = parse_c_instruction(line)
            except Exception:
                raise SyntaxErrorASM(
                    "Invalid C-instruction syntax",
                    line_no=line_no,
                    line=raw_line
                )

            if comp not in COMP:
                raise InvalidCompError(
                    comp,
                    line_no=line_no,
                    line=raw_line
                )

            if dest not in DEST:
                raise InvalidDestError(
                    dest,
                    line_no=line_no,
                    line=raw_line
                )

            if jump not in JUMP:
                raise InvalidJumpError(
                    jump,
                    line_no=line_no,
                    line=raw_line
                )

            instruction = f"111{COMP[comp]}{DEST[dest]}{JUMP[jump]}"
            binary_lines.append(instruction)

    # ================= WRITE OUTPUT =================
    out_file = filename.rsplit(".", 1)[0] + ".bin"
    with open(out_file, "w") as out:
        out.write("\n".join(binary_lines) + "\n")

    print(f"[OK] Assembled successfully → {out_file}")


# ================= ENTRY POINT =================
if __name__ == "__main__":
    if len(argv) != 2:
        print("Usage: python main.py <program.asm>")
        exit(1)

    try:
        assemble(argv[1])
    except AssemblerError as e:
        print(e)
        exit(1)

