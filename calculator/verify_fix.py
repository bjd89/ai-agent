from pkg.calculator import Calculator

calc = Calculator()
result = calc.evaluate("3 + 7 * 2")
print(f"Result of '3 + 7 * 2' is: {result}")

if result == 17:
    print("Bug fixed successfully!")
else:
    print("Bug still exists.")
