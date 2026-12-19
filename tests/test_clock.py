# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from datetime import timedelta

from athena.clock import utc_now


def test_utc_now_is_timezone_aware_utc():
    now = utc_now()
    assert now.tzinfo is not None
    assert now.utcoffset() == timedelta(0)
