def celsius_to_fahrenheit(celsius):
    result = (
        f"Celsius Temperature    : {celsius}\n"
        f"Fahrenheit Temperature : {(celsius * 9/5) + 32}"
    )
    return result


if __name__ == "__main__":
    celsius = 25
    print(celsius_to_fahrenheit(celsius))