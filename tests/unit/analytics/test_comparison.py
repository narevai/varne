from datetime import UTC, datetime
from decimal import Decimal

from varne.analytics.comparison import (
    get_container_cost_per_day_rows,
    get_container_cost_rows,
)
from varne.catalog.comparison import ContainerCost, IdleCost, compare
from varne.db.types import DatabaseBackend
from varne.providers.beszel.usage import BeszelUsage
from varne.providers.docker.service import DockerService
from varne.providers.docker.types import CostKind, CostLine

# The recorded hub has the last hour of the 20th of November 2026 in it.
NOW = datetime(2026, 11, 20, 15, tzinfo=UTC)


def sync(db: DatabaseBackend, beszel_usage: BeszelUsage) -> None:
    DockerService(
        db,
        beszel_usage,
        "stack",
        "source",
        [CostLine(CostKind.HOSTING, Decimal(1))],
        lookback_days=1,
        now=lambda: NOW,
    ).fetch_source_data()


def test_costs_come_from_the_billing_of_docker_sources(
    db: DatabaseBackend, beszel_usage: BeszelUsage
):
    sync(db, beszel_usage)

    costs = get_container_cost_rows(db, "stack")

    assert any(isinstance(cost, IdleCost) for cost in costs)
    assert any(
        isinstance(cost, ContainerCost) and cost.name == "compose-lab-elastic-search-1"
        for cost in costs
    )
    assert sum((cost.cost for cost in costs), Decimal(0)) == Decimal(2)
    assert get_container_cost_rows(db, "another stack") == []

    comparison = compare(costs)

    # a machine that costs 1 an hour costs 730 in a month, however long it was watched
    assert round(comparison.machine_cost, 2) == Decimal(730)
    assert comparison.idle < comparison.machine_cost
    assert comparison.apps[0].app == "Elasticsearch"
    assert comparison.apps[0].containers == ("compose-lab-elastic-search-1",)


def test_what_no_container_used_has_no_name_in_the_daily_costs(
    db: DatabaseBackend, beszel_usage: BeszelUsage
):
    sync(db, beszel_usage)

    rows = get_container_cost_per_day_rows(db, "stack", "source")

    assert any(row.service_name is None and row.tags == "{}" for row in rows)
    assert sum((row.cost for row in rows), Decimal(0)) == Decimal(2)
