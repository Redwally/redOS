from asteval import Interpreter
import math

aeval = Interpreter()

aeval.symtable['sqrt'] = math.sqrt
aeval.symtable['sin'] = math.sin
aeval.symtable['cos'] = math.cos
aeval.symtable['tan'] = math.tan
aeval.symtable['asin'] = math.asin
aeval.symtable['acos'] = math.acos
aeval.symtable['atan'] = math.atan
aeval.symtable['log'] = math.log
aeval.symtable['pi'] = math.pi
aeval.symtable['e'] = math.e

def description():
    return "Evaluate a mathematical expression using Python-like syntax."


def run(args):
    args = args[0]
    try:
        result = aeval(f"{args}")
        print(f"result: {result}")
    except Exception as e:
        print(f"Error with calc: {e}")


def help():
    description = (
        "Simple calculation function.\n\n"
        "Available functions:\n"
        "  - Square root: sqrt(x)\n"
        "  - Sine: sin(x) [x in radians]\n"
        "  - Cosine: cos(x) [x in radians]\n"
        "  - Tangent: tan(x) [x in radians]\n"
        "  - Arc sine: asin(x) [returns radians]\n"
        "  - Arc cosine: acos(x) [returns radians]\n"
        "  - Arc tangent: atan(x) [returns radians]\n"
        "  - Natural logarithm: log(x)\n"
        "  - Constant π: pi\n"
        "  - Constant e: e\n\n"
        "Usage example:\n"
        "  calc sqrt(16)      # returns 4\n"
        "  calc sin(pi/2)     # returns 1\n"
    )
    print(description)

