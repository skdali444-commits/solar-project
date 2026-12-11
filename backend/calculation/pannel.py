
import math


def calculate_incidence_angle(
    solar_zenith,
    solar_azimuth,
    panel_tilt=25,
    panel_azimuth=180
):

    # Convert degrees into radians
    zenith = math.radians(solar_zenith)
    sun_azimuth = math.radians(solar_azimuth)

    tilt = math.radians(panel_tilt)
    panel_direction = math.radians(panel_azimuth)

    # Cosine of incidence angle
    cos_incidence = (
        math.cos(zenith) * math.cos(tilt)
        +
        math.sin(zenith)
        * math.sin(tilt)
        * math.cos(sun_azimuth - panel_direction)
    )

    # Numerical protection
    cos_incidence = max(
        -1,
        min(1, cos_incidence)
    )

    incidence = math.degrees(
        math.acos(cos_incidence)
    )

    # Direct sunlight only when sun is above horizon
    # and rays hit the front of the panel
    effective_incidence = (
        incidence
        if solar_zenith < 90 and incidence < 90
        else None
    )

    return {
        "incidence_angle": round(incidence, 2),
        "effective_incidence": (
            round(effective_incidence, 2)
            if effective_incidence is not None
            else None
        )
    }


if __name__ == "__main__":

    result = calculate_incidence_angle(
        solar_zenith=30,
        solar_azimuth=180,
        panel_tilt=25,
        panel_azimuth=180
    )

    print("Panel Incidence:", result)
