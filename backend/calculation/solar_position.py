
import math
from datetime import datetime


LATITUDE = 24.8607
LONGITUDE = 67.0011
UTC_OFFSET = 5


def calculate_solar_position(date_time):

    day = date_time.timetuple().tm_yday

    hour = (
        date_time.hour
        + date_time.minute / 60
        + date_time.second / 3600
    )

    # Fractional year
    gamma = (
        2 * math.pi / 365
    ) * (day - 1 + (hour - 12) / 24)

    # Equation of time
    eq_time = 229.18 * (
        0.000075
        + 0.001868 * math.cos(gamma)
        - 0.032077 * math.sin(gamma)
        - 0.014615 * math.cos(2 * gamma)
        - 0.040849 * math.sin(2 * gamma)
    )

    # Solar declination
    declination = (
        0.006918
        - 0.399912 * math.cos(gamma)
        + 0.070257 * math.sin(gamma)
        - 0.006758 * math.cos(2 * gamma)
        + 0.000907 * math.sin(2 * gamma)
        - 0.002697 * math.cos(3 * gamma)
        + 0.00148 * math.sin(3 * gamma)
    )

    latitude = math.radians(LATITUDE)

    # Local solar time
    time_offset = (
        eq_time + 4 * LONGITUDE - 60 * UTC_OFFSET
    )

    true_solar_time = (
        hour * 60 + time_offset
    ) % 1440

    hour_angle = true_solar_time / 4 - 180

    hour_angle_rad = math.radians(hour_angle)

    # Solar zenith
    cos_zenith = (
        math.sin(latitude) * math.sin(declination)
        + math.cos(latitude)
        * math.cos(declination)
        * math.cos(hour_angle_rad)
    )

    cos_zenith = max(-1, min(1, cos_zenith))

    zenith = math.degrees(
        math.acos(cos_zenith)
    )

    elevation = 90 - zenith

    # Solar azimuth: clockwise from North
    azimuth = (
        math.degrees(
            math.atan2(
                math.sin(hour_angle_rad),
                math.cos(hour_angle_rad) * math.sin(latitude)
                - math.tan(declination) * math.cos(latitude)
            )
        ) + 180
    ) % 360

    return {
        "declination": round(math.degrees(declination), 2),
        "hour_angle": round(hour_angle, 2),
        "zenith": round(zenith, 2),
        "elevation": round(elevation, 2),
        "azimuth": round(azimuth, 2)
    }


if __name__ == "__main__":

    now = datetime.now()

    result = calculate_solar_position(now)

    print("Solar Position:", result)
