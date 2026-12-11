
import pandas as pd
import time
import statistics

from calculation.energy import calculate_hourly_energy
from calculation.assembly_wrapper import calculate_assembly_power

PANEL_AREA = 2.583
PANEL_EFFICIENCY = 0.213
PANEL_TILT = 25
SYSTEM_LOSSES = 0.14

# Prediction CSV already contains all required data
df = pd.read_csv("output/hourly_prediction.csv")

records = list(zip(
    df["DNI"],
    df["DHI"],
    df["GHI"],
    df["incidence_angle"],
    df["zenith"]
))

def python_calculation():
    total = 0

    for dni, dhi, ghi, angle, zenith in records:
        result = calculate_hourly_energy(
            panel_area=PANEL_AREA,
            panel_efficiency=PANEL_EFFICIENCY,
            dni=dni,
            dhi=dhi,
            ghi=ghi,
            incidence_angle=angle,
            solar_zenith=zenith,
            panel_tilt=PANEL_TILT,
            system_losses=SYSTEM_LOSSES
        )

        total += result["energy_kwh"]

    return total


def assembly_calculation():
    total = 0

    for dni, dhi, ghi, angle, zenith in records:
        power = calculate_assembly_power(
            dni=dni,
            dhi=dhi,
            ghi=ghi,
            incidence_angle=angle,
            solar_zenith=zenith,
            panel_area=PANEL_AREA,
            efficiency=PANEL_EFFICIENCY,
            panel_tilt=PANEL_TILT,
            losses=SYSTEM_LOSSES
        )

        total += power / 1000

    return total


def benchmark(name, function, repeats=5):
    times = []
    result = None

    for _ in range(repeats):
        start = time.perf_counter()
        result = function()
        end = time.perf_counter()

        times.append(end - start)

    average = statistics.mean(times)

    print(f"{name}:")
    print(f"Annual energy: {result:.4f} kWh")
    print(f"Average time: {average:.6f} seconds")
    print()

    return average


print("Total records:", len(records))
print()

python_time = benchmark("Python", python_calculation)
assembly_time = benchmark("Assembly", assembly_calculation)

print("Benchmark comparison:")

if assembly_time < python_time:
    print(f"Assembly is {python_time / assembly_time:.2f}x faster")
else:
    print(f"Python is {assembly_time / python_time:.2f}x faster")
