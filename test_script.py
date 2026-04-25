import calculator

tests = [
    "sin(30)",
    "cos(60)",
    "log(10)",
    "sqrt(16)",
    "2 + 2",
    "fact(5)",
    "2×3",
    "exp(2)",
    "2x3"
]

for t in tests:
    print(f"{t} = {calculator.safe_evaluate(t)}")
