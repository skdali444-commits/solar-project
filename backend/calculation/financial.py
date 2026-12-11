
def calculate_financials(
    annual_energy_per_panel,
    panel_count,
    electricity_rate,
    panel_unit_cost,
    inverter_cost,
    mounting_cost,
    wiring_cost,
    labour_cost,
    self_consumption=1.0
):
    if annual_energy_per_panel < 0 or panel_count <= 0:
        raise ValueError("Invalid energy or panel count")

    costs = [
        panel_unit_cost,
        inverter_cost,
        mounting_cost,
        wiring_cost,
        labour_cost
    ]

    if any(cost < 0 for cost in costs):
        raise ValueError("Costs cannot be negative")

    if electricity_rate < 0:
        raise ValueError("Electricity rate cannot be negative")

    if not 0 <= self_consumption <= 1:
        raise ValueError("Self consumption must be between 0 and 1")

    panels_total = panel_unit_cost * panel_count

    installation_cost = (
        panels_total
        + inverter_cost
        + mounting_cost
        + wiring_cost
        + labour_cost
    )

    annual_energy = annual_energy_per_panel * panel_count
    usable_energy = annual_energy * self_consumption

    annual_savings = usable_energy * electricity_rate
    monthly_savings = annual_savings / 12

    payback_years = (
        installation_cost / annual_savings
        if annual_savings > 0 else None
    )

    return {
        "panel_cost_rs": round(panels_total, 2),
        "inverter_cost_rs": round(inverter_cost, 2),
        "mounting_cost_rs": round(mounting_cost, 2),
        "wiring_cost_rs": round(wiring_cost, 2),
        "labour_cost_rs": round(labour_cost, 2),
        "total_installation_cost_rs": round(installation_cost, 2),
        "annual_energy_kwh": round(annual_energy, 2),
        "usable_energy_kwh": round(usable_energy, 2),
        "annual_savings_rs": round(annual_savings, 2),
        "monthly_savings_rs": round(monthly_savings, 2),
        "payback_years": round(payback_years, 2) if payback_years is not None else None
    }
