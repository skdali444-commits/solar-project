
# Roof dimensions in feet

ROOF_LENGTH = 50
ROOF_WIDTH = 38

# Conversion factor
FEET_TO_METERS = 0.3048


def calculate_roof_area(length, width):

    area_sqft = length * width

    length_m = length * FEET_TO_METERS
    width_m = width * FEET_TO_METERS

    area_sqm = length_m * width_m

    return {
        "length_ft": length,
        "width_ft": width,
        "area_sqft": area_sqft,
        "area_sqm": round(area_sqm, 2)
    }


def calculate_panel_capacity(
    roof_area,
    panel_length,
    panel_width,
    panel_watt
):

    panel_area = panel_length * panel_width

    # Initial theoretical estimate only
    number_of_panels = int(roof_area // panel_area)

    total_capacity = number_of_panels * panel_watt

    return {
        "number_of_panels": number_of_panels,
        "capacity_watt": total_capacity,
        "capacity_kw": round(total_capacity / 1000, 2)
    }


if __name__ == "__main__":

    roof = calculate_roof_area(
        ROOF_LENGTH,
        ROOF_WIDTH
    )

    print("Roof Information:")
    print(roof)
