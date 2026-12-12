
"""
Smart Unit Converter - Command Line
Converts length, weight, and temperature units.
"""


def convert_length(value, from_unit, to_unit):
    """Convert a length value between km, m, cm, and inch."""

    factors = {
        "km": 1000,
        "m": 1,
        "cm": 0.01,
        "inch": 0.0254
    }

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in factors or to_unit not in factors:
        raise ValueError("Unknown length unit.")

    meters = value * factors[from_unit]
    return meters / factors[to_unit]


def convert_weight(value, from_unit, to_unit):
    """Convert a weight value between kg, g, and lb."""

    factors = {
        "kg": 1,
        "g": 0.001,
        "lb": 0.45359237
    }

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in factors or to_unit not in factors:
        raise ValueError("Unknown weight unit.")

    kilograms = value * factors[from_unit]
    return kilograms / factors[to_unit]


def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between Celsius, Fahrenheit, and Kelvin."""

    from_unit = from_unit.upper()
    to_unit = to_unit.upper()

    if from_unit not in ["C", "F", "K"]:
        raise ValueError("Unknown temperature unit.")

    if to_unit not in ["C", "F", "K"]:
        raise ValueError("Unknown temperature unit.")

    # Check absolute zero
    minimum = {
        "C": -273.15,
        "F": -459.67,
        "K": 0
    }

    if value < minimum[from_unit] - 1e-9:
        raise ValueError("Temperature cannot be below absolute zero.")

    # Convert to Celsius first
    if from_unit == "C":
        celsius = value
    elif from_unit == "F":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    # Convert Celsius to target unit
    if to_unit == "C":
        return celsius
    elif to_unit == "F":
        return (celsius * 9 / 5) + 32
    else:
        return celsius + 273.15


def get_number():
    """Ask the user for a valid numeric value."""

    while True:
        try:
            return float(input("Enter value: "))
        except ValueError:
            print("Invalid input! Please enter a number.")


def main():
    """Display the menu and run the unit converter."""

    print("\n===== SMART UNIT CONVERTER =====")

    while True:
        print("\nChoose a conversion category:")
        print("1. Length (km, m, cm, inch)")
        print("2. Weight (kg, g, lb)")
        print("3. Temperature (C, F, K)")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "4":
            print("Thank you for using Smart Unit Converter!")
            break

        if choice not in ["1", "2", "3"]:
            print("Invalid choice! Please select 1, 2, 3, or 4.")
            continue

        value = get_number()

        from_unit = input("Convert from unit: ").strip()
        to_unit = input("Convert to unit: ").strip()

        try:
            if choice == "1":
                result = convert_length(value, from_unit, to_unit)

            elif choice == "2":
                result = convert_weight(value, from_unit, to_unit)

            else:
                result = convert_temperature(value, from_unit, to_unit)

            print(f"\nResult: {value:g} {from_unit} = {result:.4f} {to_unit}")

        except ValueError as error:
            print(f"Conversion error: {error}")

        while True:
            again = input("\nDo you want to convert again? (yes/no): ").strip().lower()

            if again in ["yes", "y"]:
                break
            elif again in ["no", "n"]:
                print("Thank you for using Smart Unit Converter!")
                return
            else:
                print("Please enter yes or no.")


if __name__ == "__main__":
    main()
