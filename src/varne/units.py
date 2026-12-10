from decimal import Decimal
from typing import Final

HOURS_PER_DAY: Final = Decimal(24)
HOURS_PER_YEAR: Final = 365 * HOURS_PER_DAY
HOURS_PER_MONTH: Final = HOURS_PER_YEAR / 12
DAYS_PER_MONTH: Final = HOURS_PER_MONTH / HOURS_PER_DAY

WATTS_PER_KILOWATT: Final = Decimal(1000)

MIB: Final = 1024**2
GIB: Final = 1024**3
