
import math


def calculate_hourly_energy(
    panel_area,
    panel_efficiency,
    dni,
    dhi,
    ghi,
    incidence_angle,
    solar_zenith,
    panel_tilt,
    system_losses=0.14
):
    """
    Calculate estimated solar energy for one hour.

    Irradiance: W/m²
    Area: m²
    Efficiency and losses: fractions
    Output: kWh for one hour
    """

    if not 0 <= panel_efficiency <= 1:
        raise ValueError("Efficiency must be between 0 and 1")

    if not 0 <= system_losses < 1:
        raise ValueError("System losses must be between 0 and 1")

    if min(panel_area, dni, dhi, ghi) < 0:
        raise ValueError("Area and irradiance cannot be negative")

    if solar_zenith >= 90:
        return {
            "power_watt": 0,
            "energy_kwh": 0
        }

    # Convert angles into radians
    zenith = math.radians(solar_zenith)
    tilt = math.radians(panel_tilt)
    incidence = math.radians(incidence_angle)

    # Direct irradiance on panel
    direct = dni * max(0, math.cos(incidence))

    # Diffuse irradiance using isotropic sky model
    diffuse = dhi * (1 + math.cos(tilt)) / 2

    # Ground reflected irradiance
    albedo = 0.2

    reflected = (
        ghi * albedo * (1 - math.cos(tilt)) / 2
    )

    # Total irradiance on tilted panel
    poa_irradiance = direct + diffuse + reflected

    # DC output power
    power = (
        panel_area
        * panel_efficiency
        * poa_irradiance
        * (1 - system_losses)
    )

    # One-hour energy
    energy = power / 1000

    return {
        "direct_irradiance": round(direct, 2),
        "diffuse_irradiance": round(diffuse, 2),
        "reflected_irradiance": round(reflected, 2),
        "poa_irradiance": round(poa_irradiance, 2),
        "power_watt": round(power, 2),
        "energy_kwh": round(energy, 4)
    }


if __name__ == "__main__":

    result = calculate_hourly_energy(
        panel_area=2.583,
        panel_efficiency=0.213,
        dni=700,
        dhi=100,
        ghi=750,
        incidence_angle=15,
        solar_zenith=30,
        panel_tilt=25
    )

    print("Hourly Energy Prediction:")
    print(result)
