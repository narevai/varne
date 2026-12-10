from collections import defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Final

import pandas as pd
from nicegui import run, ui

from varne.analytics.comparison import (
    DailyContainerCostRow,
    get_container_cost_per_day_rows,
)
from varne.catalog.comparison import application_of, image_of
from varne.config import SourceId, StackId
from varne.db.types import DatabaseBackend
from varne.ui.components.bar_chart import bar_chart

IDLE_LABEL: Final = "Idle"


@dataclass(frozen=True)
class ApplicationCosts:
    # `day`, `application` and `cost`, a row for each application on each day.
    applications: pd.DataFrame
    # The same columns, for what no container used.
    idle: pd.DataFrame


def frame(totals: dict[tuple[datetime, str], Decimal]) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "day": [day for day, _ in totals],
            "application": [application for _, application in totals],
            "cost": [float(cost) for cost in totals.values()],
        }
    )


def cost_per_application(rows: Sequence[DailyContainerCostRow]) -> ApplicationCosts:
    """Daily cost of every application, and apart from it what no container used."""
    applications: dict[tuple[datetime, str], Decimal] = defaultdict(Decimal)
    idle: dict[tuple[datetime, str], Decimal] = defaultdict(Decimal)

    for row in rows:
        if row.service_name is None:
            idle[row.day, IDLE_LABEL] += row.cost
        else:
            applications[row.day, application_of(image_of(row.tags))] += row.cost

    return ApplicationCosts(frame(applications), frame(idle))


def get_application_costs(
    db: DatabaseBackend, stack_id: StackId, source_id: SourceId
) -> ApplicationCosts:
    return cost_per_application(
        get_container_cost_per_day_rows(db, stack_id, source_id)
    )


async def application_costs(
    db: DatabaseBackend, stack_id: StackId, source_id: SourceId
) -> None:
    costs = await run.io_bound(get_application_costs, db, stack_id, source_id)

    if costs.applications.empty and costs.idle.empty:
        ui.label("No cost data available")
        return

    with ui.element("div").classes("chart-pair"):
        if not costs.applications.empty:
            bar_chart(
                "Cost per application (USD)",
                costs.applications,
                x="day",
                y="cost",
                series="application",
                value_format=".2~r",
            )

        if not costs.idle.empty:
            bar_chart(
                "Idle (USD)",
                costs.idle,
                x="day",
                y="cost",
                series="application",
                value_format=".2~r",
            )
