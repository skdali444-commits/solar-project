
import numpy as np
import math


def get_sun_vector(zenith, azimuth):
    z = math.radians(zenith)
    a = math.radians(azimuth)

    return np.array([
        math.sin(z) * math.sin(a),
        math.sin(z) * math.cos(a),
        math.cos(z)
    ])


def get_panel_rotation_matrix(tilt, azimuth):
    t = math.radians(tilt)
    a = math.radians(azimuth)

    cross_axis = [
        math.cos(a),
        -math.sin(a),
        0
    ]

    tilt_axis = [
        math.cos(t) * math.sin(a),
        math.cos(t) * math.cos(a),
        -math.sin(t)
    ]

    normal = [
        math.sin(t) * math.sin(a),
        math.sin(t) * math.cos(a),
        math.cos(t)
    ]

    return np.array([
        cross_axis,
        tilt_axis,
        normal
    ])


def calculate_panel_coordinates(zenith, sun_azimuth, tilt, panel_azimuth):
    sun_vector = get_sun_vector(zenith, sun_azimuth)

    rotation_matrix = get_panel_rotation_matrix(
        tilt,
        panel_azimuth
    )

    panel_vector = rotation_matrix @ sun_vector

    return {
        "panel_coordinates": panel_vector.tolist(),
        "cos_incidence": float(panel_vector[2])
    }
