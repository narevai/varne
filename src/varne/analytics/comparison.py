from datetime import datetime
from decimal import Decimal
from typing import ClassVar, cast

import ibis
from ibis.expr.types.relations import Table
from pydantic import BaseModel, ConfigDict

from varne.analytics.latest import latest_per_day
from varne.catalog.comparison import ContainerCost, IdleCost, MachineCost, image_of
from varne.config import SourceId, SourceType, StackId
from varne.db.lock import serialized
from varne.db.schema import TableFactBilling
from varne.db.types import DatabaseBackend


def get_container_costs(db: DatabaseBackend, stack_id: StackId) -> Table:
    """What every container of the stack's Docker sources cost, with its image."""
    staging = db.table(TableFactBilling().name)
    staging = staging.filter(
        staging.stack_id == stack_id,
        staging.source_type == SourceType.DOCKER.value,
    )

    return (
        latest_per_day(staging, "charge_period_start")
        .group_by("source_id", "service_name", "tags")
        .aggregate(
            cost=ibis._.billed_cost.sum(),
            hours=ibis._.consumed_quantity.sum(),
        )
        .order_by("source_id", "service_name")
    )


def get_container_costs_per_day(
    db: DatabaseBackend, stack_id: StackId, source_id: SourceId
) -> Table:
    """What every container of one Docker source cost on each day."""
    staging = db.table(TableFactBilling().name)
    staging = staging.filter(
        staging.stack_id == stack_id, staging.source_id == source_id
    )

    return (
        latest_per_day(staging, "charge_period_start")
        .group_by(
            day=ibis._.charge_period_start.truncate("D"),
            service_name=ibis._.service_name,
            tags=ibis._.tags,
        )
        .aggregate(cost=ibis._.billed_cost.sum())
        .order_by("day")
    )


class ContainerCostRow(BaseModel):
    model_config: ClassVar[ConfigDict] = ConfigDict(extra="forbid", strict=True)

    source_id: SourceId
    # `None` for what no container used.
    service_name: str | None
    tags: str
    cost: Decimal
    hours: Decimal


class DailyContainerCostRow(BaseModel):
    model_config: ClassVar[ConfigDict] = ConfigDict(extra="forbid", strict=True)

    day: datetime
    # `None` for what no container used.
    service_name: str | None
    tags: str
    cost: Decimal


def records(table: Table) -> list[dict[str, object]]:
    """The rows of a query, each to be validated by the model it is read into."""
    return cast(list[dict[str, object]], table.to_pyarrow().to_pylist())


def machine_cost(row: ContainerCostRow) -> MachineCost:
    if row.service_name is None:
        return IdleCost(row.source_id, row.cost, row.hours)

    return ContainerCost(
        row.source_id, row.service_name, image_of(row.tags), row.cost, row.hours
    )


@serialized
def get_container_cost_rows(
    db: DatabaseBackend, stack_id: StackId
) -> list[MachineCost]:
    rows = records(get_container_costs(db, stack_id))

    return [machine_cost(ContainerCostRow.model_validate(row)) for row in rows]


@serialized
def get_container_cost_per_day_rows(
    db: DatabaseBackend, stack_id: StackId, source_id: SourceId
) -> list[DailyContainerCostRow]:
    rows = records(get_container_costs_per_day(db, stack_id, source_id))

    return [DailyContainerCostRow.model_validate(row) for row in rows]
