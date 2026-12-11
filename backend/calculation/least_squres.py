
import numpy as np


def fit_irradiance_model(df, zenith_values):

    # Direct horizontal irradiance = DNI * cos(zenith)
    zenith = np.radians(np.array(zenith_values))

    direct_horizontal = (
        df["DNI"].to_numpy() * np.maximum(0, np.cos(zenith))
    )

    diffuse = df["DHI"].to_numpy()
    ghi_actual = df["GHI"].to_numpy()

    # Design matrix: X
    X = np.column_stack([
        direct_horizontal,
        diffuse,
        np.ones(len(df))
    ])

    # Least Squares solution
    coefficients, residuals, rank, singular_values = np.linalg.lstsq(
        X, ghi_actual, rcond=None
    )

    # Predicted GHI
    ghi_predicted = X @ coefficients

    # Error calculation
    rmse = np.sqrt(np.mean((ghi_actual - ghi_predicted) ** 2))

    ss_total = np.sum((ghi_actual - np.mean(ghi_actual)) ** 2)
    ss_residual = np.sum((ghi_actual - ghi_predicted) ** 2)

    r2 = 1 - (ss_residual / ss_total) if ss_total > 0 else 0

    # Condition number
    column_norms = np.linalg.norm(X, axis=0)
    X_scaled = X / np.where(column_norms == 0, 1, column_norms)

    condition_number = np.linalg.cond(X_scaled)

    return {
        "coefficients": {
            "a": float(coefficients[0]),
            "b": float(coefficients[1]),
            "c": float(coefficients[2])
        },
        "rmse": float(rmse),
        "r2_score": float(r2),
        "rank": int(rank),
        "condition_number": float(condition_number),
        "singular_values": singular_values.tolist()
    }
