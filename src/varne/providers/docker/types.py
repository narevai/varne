from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum
from typing import Final

CURRENCY: Final = "USD"
HOURS: Final = "hours"


class CostKind(StrEnum):
    HARDWARE = "hardware"
    ELECTRICITY = "electricity"
    HOSTING = "hosting"


@dataclass(frozen=True)
class CostLine:
    kind: CostKind
    cost_per_hour: Decimal
