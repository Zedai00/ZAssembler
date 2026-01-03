# symbol_table.py

class SymbolTable:
    def __init__(self):
        self.table = {
            "SP": 0,
            "LCL": 1,
            "ARG": 2,
            "THIS": 3,
            "THAT": 4,
            "SCREEN": 16384,
            "KBD": 24576,
        }
        for i in range(16):
            self.table[f"R{i}"] = i

        self.var_addr = 16

    def add_label(self, symbol, address):
        self.table[symbol] = address

    def get_address(self, symbol):
        if symbol not in self.table:
            self.table[symbol] = self.var_addr
            self.var_addr += 1
        return self.table[symbol]

    def contains(self, symbol):
        return symbol in self.table

