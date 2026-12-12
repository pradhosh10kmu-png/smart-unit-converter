
import unittest

from converter import (
    convert_length,
    convert_weight,
    convert_temperature
)


class TestSmartUnitConverter(unittest.TestCase):

    def test_km_to_m(self):
        """Test kilometer to meter conversion."""
        self.assertEqual(convert_length(1, "km", "m"), 1000)

    def test_m_to_cm(self):
        """Test meter to centimeter conversion."""
        self.assertEqual(convert_length(1, "m", "cm"), 100)

    def test_kg_to_g(self):
        """Test kilogram to gram conversion."""
        self.assertEqual(convert_weight(1, "kg", "g"), 1000)

    def test_lb_to_kg(self):
        """Test pound to kilogram conversion."""
        self.assertAlmostEqual(
            convert_weight(1, "lb", "kg"), 0.45359237
        )

    def test_celsius_to_fahrenheit(self):
        """Test Celsius to Fahrenheit conversion."""
        self.assertAlmostEqual(
            convert_temperature(100, "C", "F"), 212
        )

    def test_celsius_to_kelvin(self):
        """Test Celsius to Kelvin conversion."""
        self.assertAlmostEqual(
            convert_temperature(0, "C", "K"), 273.15
        )

    def test_temperature_below_absolute_zero(self):
        """Test rejection of temperature below absolute zero."""
        with self.assertRaises(ValueError):
            convert_temperature(-274, "C", "K")

    def test_unknown_length_unit(self):
        """Test rejection of unknown length units."""
        with self.assertRaises(ValueError):
            convert_length(10, "mile", "km")

    def test_temperature_below_zero_kelvin(self):
        """Test rejection of negative Kelvin temperature."""
        with self.assertRaises(ValueError):
            convert_temperature(-1, "K", "C")


if __name__ == "__main__":
    unittest.main()
