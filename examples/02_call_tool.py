from app.tools.builtin import calculator

if __name__ == "__main__":
    result = calculator.invoke({"expression": "(12 + 8) * 3"})
    print(result)
