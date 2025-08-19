# Basic quadratic model for temperature prediction
def temperature_model(x):
    # coefficients of the quadratic equation: ax^2 + bx + c
    a, b, c = 1, -5, 6
    return a * x**2 + b * x + c

def main():
    x = 2  # example input (e.g., time step or feature)
    temp = temperature_model(x)
    print(f"Predicted temperature at x={x} is {temp}")

if __name__ == "__main__":
    main()
