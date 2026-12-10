from datetime import UTC, datetime
from decimal import Decimal

from varne.analytics.comparison import DailyContainerCostRow
from varne.ui.components.application_costs import cost_per_application
from varne.ui.format import container_label

DAY = datetime(2026, 9, 9, tzinfo=UTC)
SEARX = '{"system": "lab", "image": "searxng/searxng:1"}'
UNKNOWN = '{"system": "lab", "image": "ghcr.io/someone/thing:1"}'


def row(
    name: str | None, tags: str, cost: int, day: datetime = DAY
) -> DailyContainerCostRow:
    return DailyContainerCostRow(
        day=day, service_name=name, tags=tags, cost=Decimal(cost)
    )


def test_containers_of_one_application_are_added_up():
    costs = cost_per_application(
        [
            row("photos", '{"image": "ghcr.io/immich-app/immich-server:1"}', 2),
            row("ml", '{"image": "ghcr.io/immich-app/immich-machine-learning:1"}', 1),
        ]
    )

    assert costs.applications["application"].tolist() == ["Immich"]
    assert costs.applications["cost"].tolist() == [3.0]


def test_what_no_container_used_is_kept_apart_from_the_applications():
    costs = cost_per_application([row(None, "{}", 20), row("s", SEARX, 1)])

    assert costs.applications["application"].tolist() == ["SearXNG"]
    assert costs.applications["cost"].tolist() == [1.0]
    assert costs.idle["application"].tolist() == ["Idle"]
    assert costs.idle["cost"].tolist() == [20.0]


def test_a_container_named_idle_is_an_application_like_any_other():
    costs = cost_per_application([row("Idle", SEARX, 1)])

    assert costs.applications["application"].tolist() == ["SearXNG"]
    assert costs.idle.empty


def test_an_application_outside_the_catalog_goes_by_the_name_of_its_image():
    costs = cost_per_application([row("a", UNKNOWN, 1), row("b", UNKNOWN, 2)])

    assert costs.applications["application"].tolist() == ["Thing"]
    assert costs.applications["cost"].tolist() == [3.0]


def test_containers_without_an_image_are_grouped_together():
    costs = cost_per_application([row("a", "{}", 1), row("b", "{}", 2)])

    assert costs.applications["application"].tolist() == ["Other"]
    assert costs.applications["cost"].tolist() == [3.0]


def test_every_day_is_kept_apart():
    other_day = datetime(2026, 9, 10, tzinfo=UTC)

    costs = cost_per_application([row("s", SEARX, 1), row("s", SEARX, 2, other_day)])

    assert costs.applications["cost"].tolist() == [1.0, 2.0]


def test_no_costs_give_empty_frames():
    costs = cost_per_application([])

    assert costs.applications.empty
    assert costs.idle.empty


def test_only_the_main_container_is_named_in_full_and_the_next_one_cut_short():
    assert container_label(("lab-immich-server-1",)) == "lab-immich-server-1"
    assert (
        container_label(("lab-immich-server-1", "lab-immich-ml-1", "lab-immich-db-1"))
        == "lab-immich-server-1, lab-i…"
    )
