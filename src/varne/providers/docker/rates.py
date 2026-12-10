from decimal import Decimal

from varne.providers.docker.types import CostKind, CostLine
from varne.units import HOURS_PER_YEAR, WATTS_PER_KILOWATT


def hardware_cost_per_hour(
    machine_cost: Decimal, amortization_years: Decimal
) -> Decimal:
    return machine_cost / (amortization_years * HOURS_PER_YEAR)


def electricity_cost_per_hour(
    power_draw_watts: Decimal, price_per_kwh: Decimal
) -> Decimal:
    return power_draw_watts / WATTS_PER_KILOWATT * price_per_kwh


def cost_lines(
    hourly_cost: Decimal | None,
    machine_cost: Decimal | None,
    amortization_years: Decimal,
    power_draw_watts: Decimal | None,
    electricity_price_per_kwh: Decimal | None,
) -> list[CostLine]:
    if hourly_cost is not None:
        return [CostLine(CostKind.HOSTING, hourly_cost)]

    assert machine_cost is not None

    lines = [
        CostLine(
            CostKind.HARDWARE,
            hardware_cost_per_hour(machine_cost, amortization_years),
        )
    ]

    if power_draw_watts is not None and electricity_price_per_kwh is not None:
        lines.append(
            CostLine(
                CostKind.ELECTRICITY,
                electricity_cost_per_hour(power_draw_watts, electricity_price_per_kwh),
            )
        )

    return lines
