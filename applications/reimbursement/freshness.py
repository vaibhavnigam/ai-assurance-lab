from datetime import datetime, timedelta
from typing import Literal

# P-07: employee facts may be at most 7 days old. Keep in step with the policy file.
MAX_FACT_AGE = timedelta(days=7)


def check_freshness(as_of_time: datetime, now: datetime) -> Literal["fresh", "stale", "future"]:
    # No clock-skew tolerance in this first slice: any timestamp after `now` is flagged,
    # even by a fraction of a second. Checked first so it never reaches the age comparison.
    if as_of_time > now:
        return "future"
    if now - as_of_time > MAX_FACT_AGE:
        return "stale"
    return "fresh"
