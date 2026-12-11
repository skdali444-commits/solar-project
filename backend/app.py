
from flask import Flask, render_template, jsonify,request
from datetime import datetime
from flask_cors import CORS
from calculation.energy import calculate_hourly_energy
from calculation.roof import calculate_roof_area
from calculation.solar_position import calculate_solar_position
from calculation.pannel import calculate_incidence_angle
from calculation.least_squres import fit_irradiance_model
import pandas as pd
from calculation.financial import calculate_financials
import os 
app = Flask(__name__)

CORS(app)
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/roof")
def roof_data():

    result = calculate_roof_area(50, 38)

    return jsonify(result)


@app.route("/api/sun")
def sun_data():

    result = calculate_solar_position(datetime.now())

    return jsonify(result)



@app.route("/api/panel")
def panel_data():

    sun = calculate_solar_position(datetime.now())

    panel = calculate_incidence_angle(
        solar_zenith=sun["zenith"],
        solar_azimuth=sun["azimuth"],
        panel_tilt=25,
        panel_azimuth=180
    )

    return jsonify(panel)


@app.route("/api/energy")
def energy_data():

    # Current sun position
    sun = calculate_solar_position(datetime.now())

    # Panel incidence angle
    panel = calculate_incidence_angle(
        solar_zenith=sun["zenith"],
        solar_azimuth=sun["azimuth"],
        panel_tilt=25,
        panel_azimuth=180
    )

    # Temporary irradiance values for testing
    # Baad mein published dataset se values aayengi
    dni = float(request.args.get("dni", 700))
    dhi = float(request.args.get("dhi", 100))
    ghi = float(request.args.get("ghi", 750))

    # Energy calculation
    energy = calculate_hourly_energy(
        panel_area=2.583,
        panel_efficiency=0.213,
        dni=dni,
        dhi=dhi,
        ghi=ghi,
        incidence_angle=panel["incidence_angle"],
        solar_zenith=sun["zenith"],
        panel_tilt=25
    )

    return jsonify({
        "sun": sun,
        "panel": panel,
        "irradiance": {
            "DNI": dni,
            "DHI": dhi,
            "GHI": ghi
        },
        "energy": energy
    })





@app.route("/api/least-squares")
def least_squares_data():

    # NASA irradiance dataset
    df = pd.read_csv(
        "data/irradiance.csv",
        parse_dates=["timestamp"]
    )

    zenith_values = []

    # Calculate solar zenith for every timestamp
    for timestamp in df["timestamp"]:
        sun = calculate_solar_position(timestamp.to_pydatetime())
        zenith_values.append(sun["zenith"])

    result = fit_irradiance_model(df, zenith_values)

    return jsonify(result)


@app.route("/api/financial", methods=["POST"])
def financial():
    data = request.get_json(silent=True)

    if data is None:
        return jsonify({"error": "Valid JSON body required"}), 400

    try:
        result = calculate_financials(
            annual_energy_per_panel=float(data["annual_energy_per_panel"]),
            panel_count=int(data["panel_count"]),
            electricity_rate=float(data["electricity_rate"]),
            panel_unit_cost=float(data["panel_unit_cost"]),
            inverter_cost=float(data["inverter_cost"]),
            mounting_cost=float(data["mounting_cost"]),
            wiring_cost=float(data["wiring_cost"]),
            labour_cost=float(data["labour_cost"]),
            self_consumption=float(data.get("self_consumption", 1.0))
        )

        return jsonify(result)

    except (KeyError, TypeError, ValueError) as e:
        return jsonify({"error": str(e)}), 400

@app.route("/api/prediction")
def prediction_data():
    hourly_path = "output/hourly_prediction.csv"

    if not os.path.exists(hourly_path):
        return jsonify({"error": "Prediction CSV not found"}), 404

    df = pd.read_csv(hourly_path)

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["date"] = df["timestamp"].dt.strftime("%Y-%m-%d")
    df["month"] = df["timestamp"].dt.strftime("%b")

    # Daily energy
    daily = (
        df.groupby("date")["energy_kwh"]
        .sum()
        .reset_index()
    )

    # Monthly energy
    monthly = (
        df.groupby("month")["energy_kwh"]
        .sum()
        .reset_index()
    )

    return jsonify({
        "total_hours": len(df),
        "annual_energy_kwh": round(df["energy_kwh"].sum(), 2),
        "hourly": df[
            ["timestamp", "energy_kwh", "DNI", "DHI", "GHI"]
        ].fillna(0).to_dict(orient="records"),
        "daily": daily.to_dict(orient="records"),
        "monthly": monthly.to_dict(orient="records")
    })
if __name__ == "__main__":
    app.run(debug=True)
