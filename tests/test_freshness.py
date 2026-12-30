from datetime import datetime, timedelta, timezone

from applications.reimbursement.freshness import check_freshness

# A fixed "now" keeps the check deterministic: it never reads the real clock.
NOW = datetime(2026, 12, 10, 12, 0, tzinfo=timezone.utc)


def test_lookup_six_days_old_is_fresh():
    assert check_freshness(NOW - timedelta(days=6), now=NOW) == "fresh"


def test_lookup_eight_days_old_is_stale():
    assert check_freshness(NOW - timedelta(days=8), now=NOW) == "stale"


def test_lookup_exactly_seven_days_old_is_fresh():
    # P-07 says "no more than 7 days", so the 7-day mark itself is still fresh.
    assert check_freshness(NOW - timedelta(days=7), now=NOW) == "fresh"


def test_lookup_seven_days_and_one_second_old_is_stale():
    # The other side of the edge: anything past 7 days, even by one second, is stale.
    assert check_freshness(NOW - timedelta(days=7, seconds=1), now=NOW) == "stale"


def test_lookup_dated_in_the_future_is_flagged():
    # A timestamp after "now" means the data or the clock is wrong. It must not read as fresh.
    assert check_freshness(NOW + timedelta(days=1), now=NOW) == "future"
