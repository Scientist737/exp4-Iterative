# Predicts temperature, humidity, and wind speed

def temperature_model(x):
    return 1 * x**2 - 5 * x + 6

def humidity_model(x):
    return 0.5 * x**2 - 3 * x + 10

def wind_speed_model(x):
    return 0.2 * x**2 + 1 * x + 5

def validate(value):
    """Ensures values don't go negative (like humidity < 0)."""
    return max(0, value)

def main():
    x = 2  # example input (time step / feature value)
    print(f"Weather Prediction at x = {x}")
    print("Temperature:", validate(temperature_model(x)))
    print("Humidity   :", validate(humidity_model(x)))
    print("Wind Speed :", validate(wind_speed_model(x)))

if __name__ == "__main__":
    main()
