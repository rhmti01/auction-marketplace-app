"""Pure-Python Solar Hijri (Jalali) <-> Gregorian date/datetime helpers."""

from __future__ import annotations

from datetime import date, datetime
import re
from zoneinfo import ZoneInfo

from django.conf import settings
from django.utils import timezone

_PERSIAN_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
_JALALI_DT_RE = re.compile(
    r"^\s*(\d{4})[/-](\d{1,2})[/-](\d{1,2})(?:[T\s-]+(\d{1,2}):(\d{1,2}))?\s*$"
)


def normalize_digits(value: str) -> str:
    """Convert Persian/Arabic-Indic numerals to ASCII digits."""
    return value.translate(_PERSIAN_DIGITS)


def gregorian_to_jalali(gy: int, gm: int, gd: int) -> tuple[int, int, int]:
    """Convert a Gregorian date (year, month, day) to Jalali (year, month, day)."""
    g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    gy2 = gy + 1 if gm > 2 else gy
    days = (
        355666
        + (365 * gy)
        + ((gy2 + 3) // 4)
        - ((gy2 + 99) // 100)
        + ((gy2 + 399) // 400)
        + gd
        + g_d_m[gm - 1]
    )
    jy = -1595 + (33 * (days // 12053))
    days %= 12053
    jy += 4 * (days // 1461)
    days %= 1461
    if days > 365:
        jy += (days - 1) // 365
        days = (days - 1) % 365
    if days < 186:
        jm = 1 + (days // 31)
        jd = 1 + (days % 31)
    else:
        jm = 7 + ((days - 186) // 30)
        jd = 1 + ((days - 186) % 30)
    return jy, jm, jd


def jalali_to_gregorian(jy: int, jm: int, jd: int) -> tuple[int, int, int]:
    """Convert a Jalali date (year, month, day) to Gregorian (year, month, day)."""
    jy += 1595
    days = (
        -355668
        + (365 * jy)
        + ((jy // 33) * 8)
        + (((jy % 33) + 3) // 4)
        + jd
        + ((jm - 1) * 31 if jm < 7 else ((jm - 7) * 30) + 186)
    )
    gy = 400 * (days // 146097)
    days %= 146097
    if days > 36524:
        days -= 1
        gy += 100 * (days // 36524)
        days %= 36524
        if days >= 365:
            days += 1
    gy += 4 * (days // 1461)
    days %= 1461
    if days > 365:
        gy += (days - 1) // 365
        days = (days - 1) % 365
    gd = days + 1
    sal_a = [
        0,
        31,
        29 if (gy % 4 == 0 and gy % 100 != 0) or (gy % 400 == 0) else 28,
        31,
        30,
        31,
        30,
        31,
        31,
        30,
        31,
        30,
        31,
    ]
    gm = 0
    while gm < 13 and gd > sal_a[gm]:
        gd -= sal_a[gm]
        gm += 1
    return gy, gm, gd


def is_jalali_leap(jy: int) -> bool:
    """Return True if the given Jalali year is a leap year."""
    try:
        gy, gm, gd = jalali_to_gregorian(jy, 12, 30)
    except ValueError:
        return False
    return gregorian_to_jalali(gy, gm, gd) == (jy, 12, 30)


def validate_jalali_ymd(jy: int, jm: int, jd: int) -> None:
    """Validate Jalali calendar bounds and raise ValueError on invalid dates."""
    if not (1300 <= jy <= 1500):
        raise ValueError("سال شمسی باید بین ۱۳۰۰ تا ۱۵۰۰ باشد.")
    if not (1 <= jm <= 12):
        raise ValueError("ماه شمسی باید بین ۱ تا ۱۲ باشد.")
    if jm <= 6:
        max_day = 31
    elif jm <= 11:
        max_day = 30
    else:
        max_day = 30 if is_jalali_leap(jy) else 29
    if not (1 <= jd <= max_day):
        raise ValueError("روز شمسی نامعتبر است.")


def format_jalali_date(value: date | datetime | None) -> str:
    """Format a date or datetime as YYYY/MM/DD in Jalali calendar."""
    if value is None:
        return "—"
    if isinstance(value, datetime):
        if timezone.is_aware(value):
            value = timezone.localtime(value)
        value = value.date()
    jy, jm, jd = gregorian_to_jalali(value.year, value.month, value.day)
    return f"{jy:04d}/{jm:02d}/{jd:02d}"


def format_jalali_datetime(value: datetime | None, *, sep: str = " ") -> str:
    """Format an aware/naive datetime as YYYY/MM/DD HH:MM in local Jalali time."""
    if value is None:
        return "—"
    if timezone.is_aware(value):
        value = timezone.localtime(value)
    jy, jm, jd = gregorian_to_jalali(value.year, value.month, value.day)
    return f"{jy:04d}/{jm:02d}/{jd:02d}{sep}{value.hour:02d}:{value.minute:02d}"


def parse_jalali_datetime(raw: str, *, require_time: bool = True) -> datetime:
    """Parse 'YYYY/MM/DD HH:MM' (or YYYY-MM-DD HH:MM) into an aware Tehran datetime."""
    cleaned = normalize_digits(raw or "")
    match = _JALALI_DT_RE.match(cleaned)
    if not match:
        raise ValueError("قالب تاریخ شمسی معتبر نیست. مثال صحیح: 1405/09/10 14:30")
    jy, jm, jd = int(match.group(1)), int(match.group(2)), int(match.group(3))
    validate_jalali_ymd(jy, jm, jd)
    if match.group(4) is None or match.group(5) is None:
        if require_time:
            raise ValueError("ساعت و دقیقه نیز باید وارد شود. مثال: 1405/09/10 14:30")
        hour, minute = 0, 0
    else:
        hour, minute = int(match.group(4)), int(match.group(5))
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError("ساعت یا دقیقه نامعتبر است.")
    gy, gm, gd = jalali_to_gregorian(jy, jm, jd)
    tz = ZoneInfo(settings.TIME_ZONE)
    return datetime(gy, gm, gd, hour, minute, tzinfo=tz)
