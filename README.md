# Solar Yield Prediction System

A solar energy prediction system designed to estimate hourly, daily, and annual solar energy production for a campus rooftop in Karachi, Pakistan.

The project uses solar geometry, panel incidence calculations, NASA POWER irradiance data, numerical methods, Python, and Assembly to estimate solar energy generation. A React dashboard displays prediction and financial results.

> **Model status:** This is an academic prediction model and has not been validated against actual campus solar installation measurements.

---

## 1. Project Objectives

The main objectives are:

- Calculate the campus roof area.
- Calculate the sun's position using solar geometry.
- Calculate the angle of incidence between sunlight and solar panels.
- Obtain hourly solar irradiance data.
- Estimate hourly solar energy production.
- Apply rotation matrices to solar geometry.
- Perform least-squares fitting on irradiance data.
- Store and process 8,760 hourly records.
- Implement an energy calculation hot loop in Assembly.
- Benchmark Python and Assembly implementations.
- Estimate installation costs, electricity savings, and payback period.
- Display results through a React dashboard.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main calculations |
| Flask | Backend REST API |
| Pandas | Hourly data processing |
| NumPy | Numerical calculations |
| NASA POWER | Solar irradiance dataset |
| NASM | Assembly programming |
| C / Windows linker | DLL integration |
| ctypes | Calling Assembly from Python |
| React + Vite | Frontend dashboard |
| Tailwind CSS | Dashboard styling |
| Recharts | Data visualization |
| Lucide React | Icons |

## 3. Project Structure

```text
solar-yield-project/
│
├── backend/
│   ├── app.py
│   ├── calculation/
│   │   ├── roof.py
│   │   ├── solar_position.py
│   │   ├── pannel.py
│   │   ├── energy.py
│   │   ├── rotation.py
│   │   ├── least_squres.py
│   │   ├── financial.py
│   │   ├── assembly_wrapper.py
│   │   ├── energy.asm
│   │   ├── energy.obj
│   │   └── energy.dll
│   │
│   ├── data/
│   │   ├── download_irradiance.py
│   │   └── irradiance.csv
│   │
│   ├── graphs/
│   │   └── plot_irradiance.py
│   │
│   ├── output/
│   │   ├── hourly_prediction.csv
│   │   └── daily_energy.csv
│   │
│   ├── predict_yeild.py
│   ├── benchmark.py
│   └── benchmark_assembly.py
│
└── frontend/
    ├── src/
    │   ├── App.jsx
    │   ├── index.css
    │   └── main.jsx
    ├── package.json
    └── vite.config.js
```

*The structure above describes the project organization; adjust paths if your actual folders differ.*

## 4. Roof Area Calculation

The campus roof dimensions supplied for the project are:

- Length: 50 feet
- Width: 38 feet

Roof area:

```text
Area = Length × Width
     = 50 × 38
     = 1900 square feet
```

Conversion into square meters:

```text
1900 × 0.092903
= 176.52 m²
```

The calculated area is the gross roof area. Actual usable panel area requires consideration of walkways, shading, setbacks, and rooftop obstructions.

## 5. Solar Position Calculation

The system calculates the sun's position for Karachi using:

- Latitude: 24.8607°
- Longitude: 67.0011°
- Time zone: Asia/Karachi

The solar position model calculates:

- Solar zenith angle
- Solar azimuth angle

These values are used to determine the direction of sunlight relative to the solar panel.

## 6. Panel Incidence Angle

The incidence angle represents the angle between incoming sunlight and the panel's surface normal.

The calculation uses:

```text
cos(AOI) =
cos(zenith) × cos(tilt)
+
sin(zenith) × sin(tilt)
× cos(sun_azimuth - panel_azimuth)
```

Assumed panel configuration:

- Panel tilt: 25°
- Panel azimuth: 180° (South)

When the sun is below the horizon, effective incidence is treated as unavailable and energy production is zero.

## 7. Irradiance Dataset

The project uses hourly irradiance data from NASA POWER.

Parameters:

- GHI: Global Horizontal Irradiance
- DNI: Direct Normal Irradiance
- DHI: Diffuse Horizontal Irradiance

Dataset period:

```text
January 1, 2025
to
December 31, 2025
```

Total records:

```text
365 × 24 = 8760 hourly records
```

The downloaded data is stored in:

```text
data/irradiance.csv
```

NASA POWER values are gridded estimates and are not direct measurements from the campus roof.

## 8. Energy Calculation

The model estimates plane-of-array irradiance using three components.

### Direct irradiance

```text
Direct = DNI × max(0, cos(AOI))
```

### Diffuse irradiance

```text
Diffuse = DHI × (1 + cos(tilt)) / 2
```

### Ground-reflected irradiance

```text
Reflected =
GHI × albedo × (1 - cos(tilt)) / 2
```

Assumed ground albedo:

```text
0.2
```

Total irradiance:

```text
POA = Direct + Diffuse + Reflected
```

Estimated panel power:

```text
Power (W) =
Panel Area × Efficiency × POA × (1 - Losses)
```

Assumed panel specifications:

| Parameter | Value |
|---|---:|
| Panel area | 2.583 m² |
| Rated power | 550 W |
| Efficiency | 21.3% |
| System losses | 14% |

Hourly energy:

```text
Energy (kWh) = Power (W) / 1000
```

This calculation assumes one-hour intervals.

## 9. Rotation Matrix

The project implements rotation matrices to transform the solar direction vector into panel coordinates.

The transformed vector is used to calculate the component perpendicular to the panel surface.

The rotation implementation is available in:

```text
calculation/rotation.py
```

The rotation matrix approach provides an additional mathematical representation of the panel orientation and solar incidence calculation.

## 10. Least-Squares Fitting

The project applies least-squares fitting to irradiance data.

The fitted model is:

```text
GHI = a × (DNI × max(0, cos(zenith)))
      + b × DHI + c
```

The implementation uses:

```python
numpy.linalg.lstsq()
```

Recorded model results:

| Metric | Result |
|---|---:|
| R² score | 0.992825 |
| RMSE | 25.1196 |
| Rank | 3 |
| Condition number | 3.06034 |

The condition number is calculated using scaled model inputs.

The high R² indicates a close fit to the dataset used for fitting. It does not establish independent predictive accuracy because the same dataset was used for fitting and evaluation.

## 11. Hourly Energy Prediction

The prediction script processes all 8,760 hourly records.

Main script:

```text
predict_yeild.py
```

Generated files:

```text
output/hourly_prediction.csv
output/daily_energy.csv
```

The hourly output includes prediction information such as:

- Timestamp
- Solar zenith
- Solar azimuth
- Incidence angle
- Power
- Energy
- DNI
- DHI
- GHI

Recorded Python annual energy result:

```text
935.2735 kWh per assumed panel
```

This result is for the assumed panel configuration, not the entire roof.

## 12. Assembly Implementation

The project implements the energy calculation hot loop in x86-64 Assembly using NASM.

Assembly source:

```text
calculation/energy.asm
```

Python integration:

```text
calculation/assembly_wrapper.py
```

The Assembly function is compiled into a Windows DLL and called using Python's `ctypes` library.

Build commands from the backend directory:

```powershell
& "C:\Users\intel\AppData\Local\bin\NASM\nasm.exe" -f win64 calculation/energy.asm -o calculation/energy.obj
```

```powershell
& "C:\msys64\ucrt64\bin\ld.exe" -m i386pep --dll --entry=DllMain --export-all-symbols -o calculation/energy.dll calculation/energy.obj
```

The linker and NASM paths may need adjustment on another computer. The DLL is built for Windows x64.

## 13. Benchmark Results

### Data structure benchmark

Recorded microbenchmark results:

| Implementation | Average time |
|---|---:|
| Python List | 0.00005797 seconds |
| NumPy Array | 0.00000663 seconds |
| Pandas Series | 0.00003198 seconds |

NumPy was approximately 8.7 times faster than the Python list in this particular test.

### Python vs Assembly

Recorded annual energy results:

| Implementation | Annual energy |
|---|---:|
| Python | 935.2735 kWh |
| Assembly | 935.2976 kWh |

Difference:

```text
0.0241 kWh
```

Recorded benchmark timing:

| Implementation | Average time |
|---|---:|
| Python | 0.022538 seconds |
| Assembly | 0.023494 seconds |

Python was approximately 1.04 times faster in this benchmark. The Assembly implementation did not outperform Python because DLL and function-call overhead affected execution time.

These are measured results from the current implementation, not universal performance claims.

## 14. Financial Analysis

The financial module estimates:

- Total panel cost
- Inverter cost
- Mounting cost
- Wiring cost
- Labour cost
- Total installation cost
- Annual electricity savings
- Monthly savings
- Payback period

Formulas:

```text
Total Installation Cost =
Panel Cost + Inverter Cost + Mounting Cost
+ Wiring Cost + Labour Cost
```

```text
Annual Energy =
Annual Energy Per Panel × Panel Count
```

```text
Usable Energy =
Annual Energy × Self Consumption
```

```text
Annual Savings =
Usable Energy × Electricity Rate
```

```text
Payback Period =
Total Installation Cost / Annual Savings
```

All financial inputs are assumptions or user-supplied estimates. Actual quotations and applicable electricity tariffs should be used for a real project.

## 15. Flask API Endpoints

The Flask backend provides the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Legacy Flask homepage, if enabled |
| GET | `/api/roof` | Roof area |
| GET | `/api/sun` | Current solar position |
| GET | `/api/panel` | Panel incidence angle |
| GET | `/api/energy` | Energy calculation |
| GET | `/api/least-squares` | Least-squares results |
| GET | `/api/prediction` | Hourly, daily and monthly predictions |
| POST | `/api/financial` | Financial calculations |

### Financial API request example

```json
{
  "annual_energy_per_panel": 935.2735,
  "panel_count": 10,
  "electricity_rate": 50,
  "panel_unit_cost": 30000,
  "inverter_cost": 80000,
  "mounting_cost": 20000,
  "wiring_cost": 10000,
  "labour_cost": 15000,
  "self_consumption": 1
}
```

The API returns installation cost, energy generation, savings and payback results.

## 16. React Dashboard

The frontend is developed using React and Vite.

Dashboard sections:

1. Overview statistics
2. Monthly energy production
3. Daily energy production
4. Solar irradiance analysis
5. Financial calculator
6. Installation cost and payback results

The React application retrieves data from Flask using HTTP requests.

CORS is enabled to allow communication between the frontend and backend during local development.

## 17. Installation and Execution

### Requirements

- Python
- uv package manager
- Node.js and npm
- NASM
- MSYS2 linker or a compatible Windows linker

### Backend setup

Open PowerShell in the backend directory.

Install Python dependencies:

```powershell
uv sync
```

If dependencies have not been added to the project yet:

```powershell
uv add flask flask-cors pandas numpy
```

Start the Flask server:

```powershell
uv run app.py
```

Backend address:

```text
http://127.0.0.1:5000
```

### Frontend setup

Open another terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the Vite development URL shown in the terminal, usually:

```text
http://localhost:5173
```

Keep both servers running while using the dashboard.

## 18. Limitations and Assumptions

The model is an academic estimate and has not been validated against actual campus installation data.

Important limitations:

- Roof dimensions are gross dimensions; usable roof area is not yet established.
- Actual panel count requires a verified roof layout.
- Panel specifications are assumed.
- Irradiance comes from NASA POWER gridded data.
- Diffuse irradiance uses a simplified isotropic sky model.
- Module temperature and detailed inverter efficiency are not independently modelled.
- Financial estimates depend on assumed electricity rates and equipment prices.
- Self-consumption and export compensation may differ in an actual installation.
- Benchmark timings depend on the computer and measurement conditions.

No real installation or physical sun-tracker controller is claimed by this software.

## 19. Final Project Outcome

The project demonstrates an end-to-end solar yield prediction workflow:

- Roof geometry
- Solar position
- Panel incidence
- Irradiance data processing
- Least-squares fitting
- Rotation matrices
- Hourly energy prediction
- Assembly integration
- Performance benchmarking
- Financial estimation
- React dashboard visualization

The resulting system processes a full year of hourly irradiance data and generates an estimated hourly energy production series for the assumed solar panel configuration.

---

**Project:** Solar Yield Prediction System  
**Location:** Karachi, Pakistan  
**Dataset:** NASA POWER, 2025  
**Prediction records:** 8,760 hourly records  
**Model status:** Academic, unvalidated estimate
