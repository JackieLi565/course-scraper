from datetime import date

import pytest

from course_scraper.core import academic_year

@pytest.mark.parametrize(
    ("today", "expected"),
    [
        (date(2026, 8, 31), "2025-2026"),
        (date(2026, 9, 1), "2026-2027"),
        (date(2026, 12, 31), "2026-2027"),
        (date(2027, 1, 1), "2026-2027"),
        (date(2027, 8, 31), "2026-2027"),
        (date(2027, 9, 1), "2027-2028"),
    ],
)
def test_academic_year(today, expected):
    assert academic_year(today) == expected
