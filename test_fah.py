from temperature import temperature_details
def test_temperature_details():
    expected_output = (
        "Celsius Temperature    : 25\n"
        "Fahrenheit Temperature : 77.0"
    )
    assert temperature_details(25) == expected_output