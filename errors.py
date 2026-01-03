# errors.py


class AssemblerError(Exception):
    """
    Base class for all assembler-related errors.
    """

    def __init__(self, message, line_no=None, line=None):
        self.message = message
        self.line_no = line_no
        self.line = line
        super().__init__(self.__str__())

    def __str__(self):
        error = f"[Assembler Error] {self.message}"
        if self.line_no is not None:
            error += f"\n  Line {self.line_no}"
        if self.line is not None:
            error += f"\n  >> {self.line.strip()}"
        return error


class InvalidCompError(AssemblerError):
    def __init__(self, comp, **kwargs):
        super().__init__(f"Invalid comp mnemonic: '{comp}'", **kwargs)


class InvalidDestError(AssemblerError):
    def __init__(self, dest, **kwargs):
        super().__init__(f"Invalid dest mnemonic: '{dest}'", **kwargs)


class InvalidJumpError(AssemblerError):
    def __init__(self, jump, **kwargs):
        super().__init__(f"Invalid jump mnemonic: '{jump}'", **kwargs)


class SyntaxErrorASM(AssemblerError):
    def __init__(self, message="Invalid instruction syntax", **kwargs):
        super().__init__(message, **kwargs)


class UndefinedSymbolError(AssemblerError):
    def __init__(self, symbol, **kwargs):
        super().__init__(f"Undefined symbol: '{symbol}'", **kwargs)
