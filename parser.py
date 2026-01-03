# parser.py

def clean_line(line):
    line = line.strip()
    if not line or line.startswith("//"):
        return None
    if "//" in line:
        line = line.split("//")[0].strip()
    return line if line else None


def parse_c_instruction(line):
    dest = None
    jump = None

    if "=" in line:
        dest, rest = line.split("=")
    else:
        rest = line

    if ";" in rest:
        comp, jump = rest.split(";")
    else:
        comp = rest

    if dest:
        dest = "".join(sorted(dest))

    return dest, comp, jump

