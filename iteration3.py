def temperature_model(x):
    return 1 * x**2 - 5 * x + 6

def humidity_model(x):
    return 0.5 * x**2 - 3 * x + 10

def wind_speed_model(x):
    return 0.2 * x**2 + 1 * x + 5

def validate(value):
    """Prevents negative values for weather parameters."""
    return max(0, value)

def main():
    while True:
        try:
            x = float(input("\nEnter time (x): "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        print("\nWeather Prediction at x =", x)
        print("Temperature:", validate(temperature_model(x)))
        print("Humidity   :", validate(humidity_model(x)))
        print("Wind Speed :", validate(wind_speed_model(x)))

        again = input("\nPredict again? (y/n): ").strip().lower()
        if again != 'y':
            print("Exiting weather predictor. Goodbye!")
            break

if __name__ == "__main__":
    main()
