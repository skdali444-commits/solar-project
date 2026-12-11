
import { useEffect, useMemo, useState } from "react";
import {
  Sun,
  Zap,
  PanelsTopLeft,
  Wallet,
  Activity,
  Cpu,
  RefreshCw,
  TrendingUp
} from "lucide-react";

import {
  ResponsiveContainer,
  BarChart,
  Bar,
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  Legend
} from "recharts";

const API = "https://solar-project-5yfk.onrender.com";

const monthOrder = [
  "Jan", "Feb", "Mar", "Apr", "May", "Jun",
  "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
];

function App() {
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const [financialInput, setFinancialInput] = useState({
    panel_count: 10,
    electricity_rate: 50,
    panel_unit_cost: 30000,
    inverter_cost: 80000,
    mounting_cost: 20000,
    wiring_cost: 10000,
    labour_cost: 15000,
    self_consumption: 1
  });

  const [financialResult, setFinancialResult] = useState(null);
  const [financialLoading, setFinancialLoading] = useState(false);
  const [financialError, setFinancialError] = useState("");

  // Fetch prediction data
  const fetchPrediction = async () => {
    try {
      setLoading(true);
      setError("");

      const response = await fetch(`${API}/api/prediction`);

      if (!response.ok) {
        throw new Error("Unable to fetch prediction data");
      }

      const data = await response.json();
      setPrediction(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchPrediction();
  }, []);

  // Sort monthly data chronologically
  const monthlyData = useMemo(() => {
    if (!prediction?.monthly) return [];

    return [...prediction.monthly].sort(
      (a, b) => monthOrder.indexOf(a.month) - monthOrder.indexOf(b.month)
    );
  }, [prediction]);

  // First 30 days for readable daily chart
  const dailyData = useMemo(() => {
    return prediction?.daily?.slice(0, 30) || [];
  }, [prediction]);

  // First 24 hours for irradiance graph
  const hourlyData = useMemo(() => {
    return prediction?.hourly?.slice(0, 24) || [];
  }, [prediction]);

  // Financial calculation
  const calculateFinancials = async (e) => {
    e.preventDefault();

    if (!prediction) return;

    try {
      setFinancialLoading(true);
      setFinancialError("");
      setFinancialResult(null);

      const payload = {
        annual_energy_per_panel: prediction.annual_energy_kwh,
        ...Object.fromEntries(
          Object.entries(financialInput).map(([key, value]) => [
            key,
            Number(value)
          ])
        )
      };

      const response = await fetch(`${API}/api/financial`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Financial calculation failed");
      }

      setFinancialResult(data);
    } catch (err) {
      setFinancialError(err.message);
    } finally {
      setFinancialLoading(false);
    }
  };

  const updateFinancialInput = (e) => {
    const { name, value } = e.target;

    setFinancialInput((prev) => ({
      ...prev,
      [name]: value
    }));
  };

  const stats = [
    {
      title: "Annual Energy",
      value: prediction
        ? Number(prediction.annual_energy_kwh).toLocaleString("en-US", {
            maximumFractionDigits: 2
          })
        : "--",
      unit: "kWh / panel",
      icon: Zap,
      color: "text-amber-500",
      bg: "bg-amber-50"
    },
    {
      title: "Roof Area",
      value: "176.52",
      unit: "Square meters",
      icon: PanelsTopLeft,
      color: "text-blue-500",
      bg: "bg-blue-50"
    },
    {
      title: "Hourly Records",
      value: prediction?.total_hours?.toLocaleString() || "--",
      unit: "Annual dataset",
      icon: Activity,
      color: "text-purple-500",
      bg: "bg-purple-50"
    },
    {
      title: "Annual Savings",
      value: financialResult
        ? Number(financialResult.annual_savings_rs).toLocaleString("en-PK")
        : "--",
      unit: "PKR",
      icon: Wallet,
      color: "text-green-500",
      bg: "bg-green-50"
    }
  ];

  const formatDate = (date) => {
    return date?.slice(5) || "";
  };

  return (
    <div className="min-h-screen bg-slate-50">

      {/* Header */}
      <header className="bg-[#101827] text-white px-6 py-5">
        <div className="max-w-7xl mx-auto flex justify-between items-center">
          <div className="flex items-center gap-3">
            <div className="bg-amber-400 p-2 rounded-lg text-slate-900">
              <Sun size={25} />
            </div>

            <div>
              <h1 className="text-xl font-bold">Solar Yield</h1>
              <p className="text-xs text-slate-400">
                Energy Prediction System
              </p>
            </div>
          </div>

          <div className="flex items-center gap-3">
            <span className="hidden sm:block text-sm text-slate-300">
              Karachi, Pakistan
            </span>

            <button
              onClick={fetchPrediction}
              className="bg-slate-800 hover:bg-slate-700 p-2 rounded-lg"
              title="Refresh data"
            >
              <RefreshCw size={18} />
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-6 py-8">

        {/* Page title */}
        <div className="mb-8">
          <h2 className="text-2xl font-bold">Dashboard Overview</h2>
          <p className="text-slate-500 mt-1 text-sm">
            Campus Roof · Solar Energy Analysis · 2025
          </p>
        </div>

        {/* Loading and errors */}
        {loading && (
          <p className="bg-white border rounded-xl p-5 mb-6 text-slate-500">
            Loading prediction data...
          </p>
        )}

        {error && (
          <div className="bg-red-50 border border-red-200 text-red-700 rounded-xl p-4 mb-6">
            {error}. Make sure Flask is running on port 5000.
          </div>
        )}

        {/* Statistics */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          {stats.map((item) => {
            const Icon = item.icon;

            return (
              <div
                key={item.title}
                className="bg-white border border-slate-200 rounded-xl p-5"
              >
                <div className="flex justify-between items-center">
                  <p className="text-sm text-slate-500">{item.title}</p>
                  <div className={`${item.bg} ${item.color} p-2 rounded-lg`}>
                    <Icon size={20} />
                  </div>
                </div>

                <h3 className="text-3xl font-bold mt-5 break-words">
                  {item.value}
                </h3>

                <p className="text-xs text-slate-400 mt-2">
                  {item.unit}
                </p>
              </div>
            );
          })}
        </div>

        {/* Monthly Energy */}
        <div className="bg-white border border-slate-200 rounded-xl p-6 mt-7">
          <div className="mb-6">
            <h3 className="font-bold text-lg">Monthly Energy Production</h3>
            <p className="text-sm text-slate-500 mt-1">
              Monthly predicted energy generation
            </p>
          </div>

          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={monthlyData}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="month" axisLine={false} tickLine={false} />
                <YAxis axisLine={false} tickLine={false} />
                <Tooltip />
                <Bar
                  dataKey="energy_kwh"
                  name="Energy"
                  fill="#F59E0B"
                  radius={[5, 5, 0, 0]}
                />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Daily Energy */}
        <div className="bg-white border border-slate-200 rounded-xl p-6 mt-6">
          <div className="mb-6">
            <h3 className="font-bold text-lg">Daily Energy Production</h3>
            <p className="text-sm text-slate-500 mt-1">
              First 30 days of the prediction year
            </p>
          </div>

          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={dailyData}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis
                  dataKey="date"
                  tickFormatter={formatDate}
                  interval={4}
                  axisLine={false}
                  tickLine={false}
                />
                <YAxis axisLine={false} tickLine={false} />
                <Tooltip />
                <Line
                  type="monotone"
                  dataKey="energy_kwh"
                  name="Daily Energy"
                  stroke="#16A34A"
                  strokeWidth={2}
                  dot={false}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Irradiance */}
        <div className="bg-white border border-slate-200 rounded-xl p-6 mt-6">
          <div className="mb-6">
            <h3 className="font-bold text-lg">Solar Irradiance Analysis</h3>
            <p className="text-sm text-slate-500 mt-1">
              DNI, DHI and GHI · First 24 hours
            </p>
          </div>

          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={hourlyData}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis
                  dataKey="timestamp"
                  tickFormatter={(value) => value.slice(11, 16)}
                  interval={3}
                  axisLine={false}
                  tickLine={false}
                />
                <YAxis axisLine={false} tickLine={false} />
                <Tooltip />
                <Legend />
                <Line
                  type="monotone"
                  dataKey="DNI"
                  stroke="#F59E0B"
                  dot={false}
                  name="DNI"
                />
                <Line
                  type="monotone"
                  dataKey="DHI"
                  stroke="#3B82F6"
                  dot={false}
                  name="DHI"
                />
                <Line
                  type="monotone"
                  dataKey="GHI"
                  stroke="#16A34A"
                  dot={false}
                  name="GHI"
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Financial Calculator */}
        <section className="bg-white border border-slate-200 rounded-xl p-6 mt-7">
          <div className="flex items-center gap-3 mb-6">
            <div className="bg-green-50 text-green-600 p-3 rounded-lg">
              <Wallet size={22} />
            </div>
            <div>
              <h3 className="font-bold text-lg">Financial Analysis</h3>
              <p className="text-sm text-slate-500">
                Calculate installation cost and expected savings
              </p>
            </div>
          </div>

          <form onSubmit={calculateFinancials}>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">

              {[
                ["panel_count", "Panel Count"],
                ["electricity_rate", "Electricity Rate (Rs/kWh)"],
                ["panel_unit_cost", "Cost Per Panel (Rs)"],
                ["inverter_cost", "Inverter Cost (Rs)"],
                ["mounting_cost", "Mounting Cost (Rs)"],
                ["wiring_cost", "Wiring Cost (Rs)"],
                ["labour_cost", "Labour Cost (Rs)"]
              ].map(([name, label]) => (
                <div key={name}>
                  <label className="block text-sm font-medium text-slate-600 mb-2">
                    {label}
                  </label>

                  <input
                    type="number"
                    name={name}
                    min="0"
                    step="any"
                    required
                    value={financialInput[name]}
                    onChange={updateFinancialInput}
                    className="w-full border border-slate-300 rounded-lg px-3 py-2.5 outline-none focus:border-amber-500"
                  />
                </div>
              ))}

              <div>
                <label className="block text-sm font-medium text-slate-600 mb-2">
                  Self Consumption (0–1)
                </label>
                <input
                  type="number"
                  name="self_consumption"
                  min="0"
                  max="1"
                  step="0.01"
                  required
                  value={financialInput.self_consumption}
                  onChange={updateFinancialInput}
                  className="w-full border border-slate-300 rounded-lg px-3 py-2.5 outline-none focus:border-amber-500"
                />
              </div>
            </div>

            <button
              type="submit"
              disabled={!prediction || financialLoading}
              className="mt-6 bg-[#101827] hover:bg-slate-700 disabled:opacity-50 text-white px-6 py-3 rounded-lg text-sm font-medium"
            >
              {financialLoading ? "Calculating..." : "Calculate Financial Results"}
            </button>
          </form>

          {financialError && (
            <p className="text-red-600 text-sm mt-4">{financialError}</p>
          )}

          {financialResult && (
            <div className="mt-7 border-t pt-6">
              <h4 className="font-bold mb-4">Calculation Results</h4>

              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                {[
                  ["Total Installation Cost", financialResult.total_installation_cost_rs, "Rs"],
                  ["Annual Energy", financialResult.annual_energy_kwh, "kWh"],
                  ["Annual Savings", financialResult.annual_savings_rs, "Rs"],
                  ["Monthly Savings", financialResult.monthly_savings_rs, "Rs"],
                  ["Payback Period", financialResult.payback_years ?? "N/A", "Years"]
                ].map(([label, value, unit]) => (
                  <div key={label} className="bg-slate-50 rounded-lg p-4">
                    <p className="text-sm text-slate-500">{label}</p>
                    <p className="text-xl font-bold mt-2">
                      {typeof value === "number"
                        ? value.toLocaleString("en-PK")
                        : value}{" "}
                      <span className="text-xs font-normal text-slate-500">
                        {unit}
                      </span>
                    </p>
                  </div>
                ))}
              </div>
            </div>
          )}
        </section>

        {/* Footer */}
        <footer className="text-center text-xs text-slate-400 mt-10 pb-5">
          Solar Yield Prediction System · Academic Project
          <p className="mt-1">
            Prediction model is unvalidated. Results depend on model assumptions.
          </p>
        </footer>

      </main>
    </div>
  );
}

export default App;
