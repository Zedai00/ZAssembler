# Python Assembler

A **modular two-pass assembler written in Python** that translates assembly language programs into machine code for a custom **16-bit CPU architecture**. The project is structured like a real compiler/assembler, with clear separation of concerns and **detailed error reporting**.

This assembler is suitable for **computer architecture projects**, **custom CPU designs**, and **Logisim-based simulations**.

---

## ✨ Features

* Two-pass assembly (label resolution + code generation)
* Clean **multi-file architecture**
* Supports **A-instructions** and **C-instructions**
* Full **symbol table** with predefined registers
* Automatic **variable allocation** starting at RAM address 16
* Generates **16-bit binary (.bin)** output
* **Line-numbered, human-readable error messages**
* Easy to extend with hex output, macros, or debugging

---

## 🏗️ Architecture Overview

* **Word size:** 16 bits
* **Instruction types:**

  * **A-instruction:** `0vvvvvvvvvvvvvvv`
  * **C-instruction:** `111 a cccccc ddd jjj`
* **Memory model:**

  * ROM → instruction memory
  * RAM → registers and variables

### Predefined Symbols

```
R0 – R15
SP, LCL, ARG, THIS, THAT
SCREEN (16384)
KBD (24576)
```

---

## 📂 Project Structure

```
assembler/
│── main.py             # Entry point, two-pass assembly logic
│── parser.py           # Input cleanup and instruction parsing
│── code.py             # COMP / DEST / JUMP binary mappings
│── symbol_table.py     # Symbol handling and RAM allocation
│── errors.py           # Custom assembler error classes
│── README.md
```

---

## 🔄 How It Works

### 1️⃣ First Pass — Label Resolution

* Reads the source file line by line
* Removes comments and whitespace
* Detects labels like `(LOOP)`
* Stores label → ROM address mappings

### 2️⃣ Second Pass — Code Generation

* Translates A- and C-instructions into binary
* Resolves symbols and predefined registers
* Allocates new variables starting at RAM address **16**
* Writes final machine code to a `.bin` file

---

## ▶️ Usage

Assemble a program from the command line:

```bash
python main.py program.asm
```

### Output

```
program.bin
```

The output file contains **one 16-bit instruction per line**, ready to be loaded into ROM.

---

## 🧾 Example

### Assembly Input

```asm
@R0
D=M
@counter
M=1
(LOOP)
@LOOP
0;JMP
```

### Binary Output

```
0000000000000000
1111110000010000
0000000000010000
1110111111001000
0000000000000100
1110101010000111
```

---

## ❌ Error Handling

The assembler stops with clear, line-numbered errors such as:

* Invalid `comp`, `dest`, or `jump` mnemonics
* Malformed instructions
* Unclosed or invalid labels
* Out-of-range A-instruction constants

### Example Error

```
[Assembler Error] Invalid comp mnemonic: 'D++1'
  Line 12
  >> D=D++1
```

---

## 🎯 Use Cases

* Custom CPU / ISA experimentation
* Learning how real assemblers work
* Loading programs into **Logisim ROMs**
* Interview-ready systems / low-level projects

---

## 🚀 Possible Extensions

* Hex output (`.hex`)
* Macro support
* Debug / trace mode
* Multiple error collection
* Unit tests for parser and code tables

---

## 📜 License

This project is intended for **learning and experimentation**. You are free to modify, extend, and reuse it.

---

**Built in Python 🐍 to understand computers from the ground up.**

