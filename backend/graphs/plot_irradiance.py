
import pandas as pd
import matplotlib.pyplot as plt

# CSV read
df = pd.read_csv(
    "../data/irradiance.csv",
    parse_dates=["timestamp"],
    index_col="timestamp"
)

# 15 June ka data
day = df.loc["2025-06-15"]

# Hourly graph
plt.figure(figsize=(12, 6))

plt.plot(day.index.hour, day["GHI"], label="GHI")
plt.plot(day.index.hour, day["DNI"], label="DNI")
plt.plot(day.index.hour, day["DHI"], label="DHI")

plt.xlabel("Hour")
plt.ylabel("Irradiance (W/m²)")
plt.title("Karachi Solar Irradiance - 15 June 2025")

plt.legend()
plt.grid()
plt.xticks(range(24))
plt.tight_layout()

plt.savefig("hourly_graph.png")
plt.show()


# Monthly graph
daily_energy = df["GHI"].resample("D").sum() / 1000
monthly_energy = daily_energy.resample("ME").sum()

plt.figure(figsize=(12, 6))

plt.bar(
    monthly_energy.index.strftime("%B"),
    monthly_energy.values
)

plt.xlabel("Month")
plt.ylabel("Irradiation (kWh/m²)")
plt.title("Monthly Solar Irradiation - Karachi")

plt.xticks(rotation=45)
plt.grid(axis="y")
plt.tight_layout()

plt.savefig("monthly_graph.png")
plt.show()
