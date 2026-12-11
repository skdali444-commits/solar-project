
from calculation.energy import calculate_hourly_energy
from calculation.assembly_wrapper import calculate_assembly_power

# Same input for both implementations
inputs = {
    "panel_area": 2.583,
    "panel_efficiency": 0.213,
    "dni": 700,
    "dhi": 100,
    "ghi": 750,
    "incidence_angle": 15,
    "solar_zenith": 30,
    "panel_tilt": 25
}

# Python calculation
python_result = calculate_hourly_energy(
    panel_area=inputs["panel_area"],
    panel_efficiency=inputs["panel_efficiency"],
    dni=inputs["dni"],
    dhi=inputs["dhi"],
    ghi=inputs["ghi"],
    incidence_angle=inputs["incidence_angle"],
    solar_zenith=inputs["solar_zenith"],
    panel_tilt=inputs["panel_tilt"]
)

# Assembly calculation
assembly_power = calculate_assembly_power(
    dni=inputs["dni"],
    dhi=inputs["dhi"],
    ghi=inputs["ghi"],
    incidence_angle=inputs["incidence_angle"],
    solar_zenith=inputs["solar_zenith"],
    panel_area=inputs["panel_area"],
    efficiency=inputs["panel_efficiency"],
    panel_tilt=inputs["panel_tilt"]
)

python_power = python_result["power_watt"]
difference = abs(python_power - assembly_power)

print("\n--- Python vs Assembly ---")
print("Python Power:", python_power, "W")
print("Assembly Power:", round(assembly_power, 2), "W")
print("Difference:", round(difference, 6), "W")
print("Assembly Energy:", round(assembly_power / 1000, 4), "kWh")

if difference < 0.01:
    print("\nSUCCESS: Both calculations match!")
else:
    print("\nWARNING: Results do not match!")
