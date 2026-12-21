"""Convert Celsius to Fahrenheit."""
def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32

if __name__ == "__main__":
    print(f"20 C = {celsius_to_fahrenheit(20):.1f} F")
