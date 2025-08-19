# Cache to store previous results
cache = {}

def temperature_model(x):
    return 1 * x**2 - 5 * x + 6

def humidity_model(x):
    return 0.5 * x**2 - 3 * x + 10

def wind_speed_model(x):
    return 0.2 * x**2 + 1 * x + 5

def validate(v):
    """Prevent negative values for weather parameters."""
    return max(0, v)

def predict_all(x):
    if x in cache:
        print("Using cached result...")
        return cache[x]

    result = (
        validate(temperature_model(x)),
        validate(humidity_model(x)),
        validate(wind_speed_model(x))
    )
    cache[x] = result
    return result

def main():
    while True:
        try:
            x = float(input("\nEnter time (x): "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        temp, hum, wind = predict_all(x)
        print("\nWeather Prediction at x =", x)
        print(f"Temperature: {temp:.2f} °C")
        print(f"Humidity   : {hum:.2f} %")
        print(f"Wind Speed : {wind:.2f} km/h")

        if input("\nPredict again? (y/n): ").strip().lower() != 'y':
            print("Exiting weather predictor. Goodbye!")
            break

if __name__ == "__main__":
    main()
