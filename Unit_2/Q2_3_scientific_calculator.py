# Name: <Yushant Sahu> | Roll No: <ERP = RU-25-11652> | Unit: 2 | Question: 2.3
import math
class NegativeSqrtError(Exception): pass

ops = {"add": lambda: a + b, "sub": lambda: a - b, "mul": lambda: a * b, "div": lambda: a / b,
       "pow": lambda: math.pow(a, b), "sqrt": lambda: math.sqrt(a), "log": lambda: math.log(a),
       "sin": lambda: math.sin(math.radians(a)), "cos": lambda: math.cos(math.radians(a)),
       "tan": lambda: math.tan(math.radians(a))}
history, tries = [], 0
while True:
    o = input("\nadd sub mul div pow sqrt log sin cos tan history quit: ").lower()
    if o == "quit": break
    if o == "history": print(history); continue
    if o not in ops: print("Unknown operation"); continue
    tries += 1
    try:
        a = float(input("a: ")); b = float(input("b: ")) if o in ("add", "sub", "mul", "div", "pow") else 0
        if o == "sqrt" and a < 0: raise NegativeSqrtError("Square root of negative number")
        r = round(ops[o](), 8)
    except ZeroDivisionError: print("Cannot divide by zero")
    except OverflowError: print("Result too large")
    except NegativeSqrtError as e: print("Custom error:", e)
    except ValueError as e: print("Value error:", e)
    else: history.append(f"{o}({a},{b}) = {r}"); print("Result:", r)
    finally: print(f"[AUDIT] attempts={tries}, successful={len(history)}")
