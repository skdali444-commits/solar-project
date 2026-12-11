
import pandas as pd
from pathlib import Path

from calculation.solar_position import calculate_solar_position
from calculation.pannel import calculate_incidence_angle
from calculation.energy import calculate_hourly_energy
from calculation.assembly_wrapper import calculate_assembly_power


# Panel specifications (temporary example)
PANEL_AREA = 2.583
PANEL_EFFICIENCY = 0.213
PANEL_TILT = 25
PANEL_AZIMUTH = 180
SYSTEM_LOSSES = 0.14

# Read NASA CSV
df = pd.read_csv(
    "data/irradiance.csv",
    parse_dates=["timestamp"],
    index_col="timestamp"
)

df = df.dropna(subset=["GHI", "DNI", "DHI"])

results = []

python_annual_energy = 0
assembly_annual_energy = 0

# Calculate energy for every hour
for timestamp, row in df.iterrows():

    # Sun position
    sun = calculate_solar_position(
        timestamp.to_pydatetime()
    )

    # Panel incidence angle
    panel = calculate_incidence_angle(
        solar_zenith=sun["zenith"],
        solar_azimuth=sun["azimuth"],
        panel_tilt=PANEL_TILT,
        panel_azimuth=PANEL_AZIMUTH
    )

    # Python calculation (for comparison)
    python_energy = calculate_hourly_energy(
        panel_area=PANEL_AREA,
        panel_efficiency=PANEL_EFFICIENCY,
        dni=row["DNI"],
        dhi=row["DHI"],
        ghi=row["GHI"],
        incidence_angle=panel["incidence_angle"],
        solar_zenith=sun["zenith"],
        panel_tilt=PANEL_TILT,
        system_losses=SYSTEM_LOSSES
    )

    # Assembly calculation
    assembly_power = calculate_assembly_power(
        dni=row["DNI"],
        dhi=row["DHI"],
        ghi=row["GHI"],
        incidence_angle=panel["incidence_angle"],
        solar_zenith=sun["zenith"],
        panel_area=PANEL_AREA,
        efficiency=PANEL_EFFICIENCY,
        panel_tilt=PANEL_TILT,
        losses=SYSTEM_LOSSES
    )

    assembly_energy = assembly_power / 1000

    python_annual_energy += python_energy["energy_kwh"]
    assembly_annual_energy += assembly_energy

    results.append({
        "timestamp": timestamp,
        "zenith": sun["zenith"],
        "azimuth": sun["azimuth"],
        "incidence_angle": panel["incidence_angle"],
        "python_power_watt": python_energy["power_watt"],
        "assembly_power_watt": round(assembly_power, 2),
        "energy_kwh": round(assembly_energy, 4),
        "DNI": row["DNI"],
"DHI": row["DHI"],
"GHI": row["GHI"],
    })


# Convert results to DataFrame
prediction = pd.DataFrame(results)

# Daily energy using Assembly results
daily_energy = (
    prediction
    .set_index("timestamp")["energy_kwh"]
    .resample("D")
    .sum()
)

# Annual energy
difference = abs(
    python_annual_energy - assembly_annual_energy
)

# Save results
Path("output").mkdir(exist_ok=True)

prediction.to_csv(
    "output/hourly_prediction.csv",
    index=False
)

daily_energy.to_csv(
    "output/daily_energy.csv"
)

# Display results
print("\nHourly prediction:")
print(prediction.head())

print("\nTotal hours processed:")
print(len(prediction))

print("\nPython annual energy:")
print(round(python_annual_energy, 2), "kWh")

print("\nAssembly annual energy:")
print(round(assembly_annual_energy, 2), "kWh")

print("\nAnnual difference:")
print(round(difference, 4), "kWh")

print("\nDaily energy:")
print(daily_energy.head())

print("\nFiles saved in output folder!")
