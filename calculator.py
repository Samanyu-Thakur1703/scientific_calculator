import math
import re


def safe_evaluate (expression: str ) -> str:
    try:

        expression = expression.replace("×", "*")
        expression = expression.replace("÷", "/")
        expression = expression.replace("^", "**")
        expression = expression.replace("π", "pi")

        allowed_names = {
            "sin": lambda x:math.sin(math.radians(x)),
            "cos": lambda x:math.cos(math.radians(x)),
            "tan": lambda x:math.tan(math.radians(x)),
            "asin": lambda x:math.asin(math.radians(x)),
            "acos": lambda x:math.acos(math.radians(x)),
            "atan": lambda x:math.atan(math.radians(x)),



            "log": math.log10,
            "ln": math.log,
            "log2": math.log2,
            'sqrt': math.sqrt,
            "cbrt": lambda x: x**(1/3),
            "pow": math.pow,
            "exp": math.exp,
            "abs": abs,
            "ceil": math.ceil,
            "floor": math.floor,
            "fact": math.factorial,
            "pi": math.pi,
            "e": math.e,
        }

        results = eval(expression, {"__builtins__": {}}, allowed_names)

        if isinstance(results,float):
            if results.is_integer():
                return str(int(results))
            return f"{results:.10g}"
        
        return str(results)
    
    except ZeroDivisionError:
        return "Error: Division by zero"
    except ValueError as ve:
        return f"Error: {ve}"
    except OverflowError:
        return "Error: Result too large"
    except SyntaxError:
        return "Error: Invalid syntax"
    except Exception as e:
        return f"Error: {e}"
    



def evaluate_percentage(expression:str) -> str:
    try:
        simple = re.fullmatch(r"([\d.]+)%", expression.strip())
        if simple:
            return str(float(simple.group(1)) / 100)
        

        expression = re.sub(r"([\d.]+)%", r"(\1/100)", expression)
        return safe_evaluate(expression)
    except Exception:
        return "Error: Invalid Expression"


def format_history_entry(expression: str, result: str) -> dict:
    return {"expression": expression, "result": result}