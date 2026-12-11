
import ctypes
import math
from pathlib import Path

dll_path = Path(__file__).parent / "energy.dll"

library = ctypes.CDLL(str(dll_path))

calculate_energy_asm = library.calculate_energy_asm
calculate_energy_asm.argtypes = [ctypes.c_double] * 9
calculate_energy_asm.restype = ctypes.c_double


def calculate_assembly_power(
    dni, dhi, ghi, incidence_angle, solar_zenith,
    panel_area, efficiency, panel_tilt, losses=0.14
):
    cos_aoi = math.cos(math.radians(incidence_angle))
    cos_zenith = math.cos(math.radians(solar_zenith))
    cos_tilt = math.cos(math.radians(panel_tilt))

    return calculate_energy_asm(
        dni, dhi, ghi, cos_aoi, cos_zenith,
        panel_area, efficiency, cos_tilt, losses
    )
