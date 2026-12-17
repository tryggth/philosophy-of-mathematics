#!/usr/bin/env python3
"""
Deterministic TTS text-normalization module for the Philosophy of Mathematics Tetralogy.

Expands:
  1. Raw 'zero-sorry' -> 'sorry-free' (defensive audio-prosody hygiene).
  2. All `<number> BM` / `<number> AM` era coordinates and spans into explicit
     cardinal English words + dotted initialisms ("zero A.M.", "ten A.M.",
     "sixty-two B.M.", "two thousand three hundred twenty-five B.M.").
  3. All calendar years (1100-2099), decades (1930s, 1970s), year ranges
     (1994-1995), and BCE/CE dates into natural spoken English year phrasing
     ("eighteen seventy-seven", "nineteen thirty-nine", "twenty twenty-six",
     "three hundred B.C.E.").
  4. All comma-formatted cardinals, decimals, ordinals, wall-clock times, Roman
     Part numerals, and remaining digits so ZERO raw `[0-9]` characters reach TTS.
"""

import re
from typing import Dict, List, Optional

ONES = [
    "zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
    "seventeen", "eighteen", "nineteen",
]

TENS = [
    "", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety",
]

DECADE_PLURAL = {
    0: "hundreds",
    10: "tens",
    20: "twenties",
    30: "thirties",
    40: "forties",
    50: "fifties",
    60: "sixties",
    70: "seventies",
    80: "eighties",
    90: "nineties",
}

ORDINALS = {
    1: "first",
    2: "second",
    3: "third",
    4: "fourth",
    5: "fifth",
    6: "sixth",
    7: "seventh",
    8: "eighth",
    9: "ninth",
    10: "tenth",
    11: "eleventh",
    12: "twelfth",
    13: "thirteenth",
    14: "fourteenth",
    15: "fifteenth",
    16: "sixteenth",
    17: "seventeenth",
    18: "eighteenth",
    19: "nineteenth",
    20: "twentieth",
    21: "twenty-first",
    24: "twenty-fourth",
    30: "thirtieth",
}

QUANTITY_NOUNS = (
    r"lines|pages|lemmas|theorems|classes|subclasses|branches|entries|articles|"
    r"definitions|equations|elements|bricks|years|centuries|decades|steps|doors|"
    r"entrances|models|points|edges|vertices|faces|words|bytes|characters|"
    r"theories|typeclasses|instances|specialties|sub-lemmas|examples|cases|"
    r"milliseconds|seconds|minutes|hours|dollars|percent|times|ways|items|terms|"
    r"problems|configurations|manuscripts|topics|primes|digits|zeros|edits|modules|"
    r"defects|mathematicians|participants|subjects|million|thousand"
)

DATE_PREFIXES = (
    r"(?:in|by|from|since|around|until|till|after|before|between|circa|c\.|"
    r"during|through|throughout|of|early|mid|late|autumn|spring|summer|winter|"
    r"january|february|march|april|may|june|july|august|september|october|"
    r"november|december)"
)


def two_digit_words(n: int) -> str:
    if n < 0 or n > 99:
        raise ValueError(f"two_digit_words out of range: {n}")
    if n < 20:
        return ONES[n]
    t, u = divmod(n, 10)
    return TENS[t] if u == 0 else f"{TENS[t]}-{ONES[u]}"


def _below_thousand(n: int) -> str:
    if n < 0 or n >= 1000:
        raise ValueError(f"_below_thousand out of range: {n}")
    h, rem = divmod(n, 100)
    parts = []
    if h:
        parts.append(f"{ONES[h]} hundred")
    if rem:
        parts.append(two_digit_words(rem))
    return " ".join(parts) if parts else "zero"


def int_to_cardinal(n: int) -> str:
    """Convert any integer to clean spoken English cardinal words."""
    if n < 0:
        return "minus " + int_to_cardinal(-n)
    if n == 0:
        return "zero"

    scales = [
        (10**33, "decillion"),
        (10**30, "nonillion"),
        (10**27, "octillion"),
        (10**24, "septillion"),
        (10**21, "sextillion"),
        (10**18, "quintillion"),
        (10**15, "quadrillion"),
        (10**12, "trillion"),
        (10**9, "billion"),
        (10**6, "million"),
        (10**3, "thousand"),
    ]
    if n >= 10**36:
        # Digit-by-digit fallback for integers >= 10^36
        return " ".join(ONES[int(ch)] for ch in str(n))
    parts = []
    rem = n
    for value, name in scales:
        q, rem = divmod(rem, value)
        if q:
            parts.append(f"{_below_thousand(q)} {name}")
    if rem:
        parts.append(_below_thousand(rem))
    return " ".join(parts)


def year_to_words(year: int) -> str:
    """Convert a CE calendar year (1..2099) into natural spoken English year words."""
    if year < 1:
        raise ValueError(f"Invalid positive year: {year}")
    if year < 1000:
        return int_to_cardinal(year)
    if year == 2000:
        return "two thousand"
    if 2001 <= year <= 2009:
        return f"two thousand {ONES[year - 2000]}"
    if 2010 <= year <= 2099:
        return f"twenty {two_digit_words(year - 2000)}"
    if 1100 <= year <= 1999:
        hi, lo = divmod(year, 100)
        if lo == 0:
            return f"{two_digit_words(hi)} hundred"
        if 1 <= lo <= 9:
            return f"{two_digit_words(hi)} oh-{ONES[lo]}"
        return f"{two_digit_words(hi)} {two_digit_words(lo)}"
    if year == 1000:
        return "one thousand"
    lo = year - 1000
    if lo < 10:
        return f"ten oh-{ONES[lo]}"
    return f"ten {two_digit_words(lo)}"


def decade_to_words(year_decade: int) -> str:
    """Convert a 4-digit decade base (e.g. 1930 for '1930s') into spoken English."""
    if year_decade == 2000:
        return "two thousands"
    if 2010 <= year_decade <= 2090 and year_decade % 10 == 0:
        return f"twenty {DECADE_PLURAL[year_decade - 2000]}"
    hi, lo = divmod(year_decade, 100)
    if lo == 0:
        return f"{two_digit_words(hi)} hundreds"
    return f"{two_digit_words(hi)} {DECADE_PLURAL[lo]}"


def _record_audit(
    audit: Optional[List[Dict[str, str]]],
    category: str,
    before: str,
    after: str,
) -> str:
    if audit is not None:
        audit.append({"category": category, "before": before, "after": after})
    return after


def normalize_hygiene(text: str, audit: Optional[List[Dict[str, str]]] = None) -> str:
    """Enforce tetralogy audio-hygiene guards prior to numeric/era normalization."""
    s = re.sub(
        r"\b(?:zero|0)[-\s]sorry\b",
        lambda m: _record_audit(audit, "audio_hygiene", m.group(0), "sorry-free"),
        text,
        flags=re.IGNORECASE,
    )
    return s


def normalize_bm_am(text: str, audit: Optional[List[Dict[str, str]]] = None) -> str:
    """Convert all BM/AM Mathocalypse coordinates and ranges into explicit spoken words + dotted initialisms."""
    s = text

    # 0. Wall-clock lowercase time e.g. "9:00 a.m." -> "nine o'clock in the morning"
    def _clock_am(m):
        hr, mn = int(m.group(1)), int(m.group(2))
        repl = f"{int_to_cardinal(hr)} o'clock in the morning" if mn == 0 else f"{int_to_cardinal(hr)} {two_digit_words(mn)} in the morning"
        return _record_audit(audit, "clock_time", m.group(0), repl)

    s = re.sub(r"\b(\d{1,2}):(\d{2})\s*a\.m\.", _clock_am, s)

    def _clock_pm(m):
        hr, mn = int(m.group(1)), int(m.group(2))
        repl = f"{int_to_cardinal(hr)} o'clock in the afternoon" if mn == 0 else f"{int_to_cardinal(hr)} {two_digit_words(mn)} in the afternoon"
        return _record_audit(audit, "clock_time", m.group(0), repl)

    s = re.sub(r"\b(\d{1,2}):(\d{2})\s*p\.m\.", _clock_pm, s)

    # 1. Explicit paired BM/AM ranges: e.g. "398 BM–154 BM", "62 BM to 0 AM"
    def _paired_era(m):
        n1 = int(m.group(1).replace(",", ""))
        e1 = "B.M." if m.group(2) == "BM" else "A.M."
        n2 = int(m.group(3).replace(",", ""))
        e2 = "B.M." if m.group(4) == "BM" else "A.M."
        repl = f"{int_to_cardinal(n1)} {e1} to {int_to_cardinal(n2)} {e2}"
        return _record_audit(audit, "bm_am_range", m.group(0), repl)

    s = re.sub(
        r"\b(\d[\d,]*)\s*(BM|AM)\s*(?:--|–|-|\bto\b)\s*(\d[\d,]*)\s*(BM|AM)\b",
        _paired_era,
        s,
    )

    # 2. Shared-unit ranges: e.g. "56–48 BM", "1–20 AM"
    def _shared_era(m):
        n1 = int(m.group(1).replace(",", ""))
        n2 = int(m.group(2).replace(",", ""))
        era = "B.M." if m.group(3) == "BM" else "A.M."
        repl = f"{int_to_cardinal(n1)} to {int_to_cardinal(n2)} {era}"
        return _record_audit(audit, "bm_am_range", m.group(0), repl)

    s = re.sub(
        r"\b(\d[\d,]*)\s*(?:--|–|-|\bto\b)\s*(\d[\d,]*)\s+(BM|AM)\b",
        _shared_era,
        s,
    )

    # 3. Single `<number> BM` or `<number> AM` (including `0 AM` -> `zero A.M.`)
    def _single_era(m):
        n = int(m.group(1).replace(",", ""))
        era = "B.M." if m.group(2) == "BM" else "A.M."
        repl = f"{int_to_cardinal(n)} {era}"
        return _record_audit(audit, "bm_am", m.group(0), repl)

    s = re.sub(r"\b(\d[\d,]*)\s*(BM|AM)\b", _single_era, s)

    # 4. Standalone uppercase BM / AM tokens
    s = re.sub(r"\bBM\s*/\s*AM\b", lambda m: _record_audit(audit, "bm_am_label", m.group(0), "B.M. and A.M."), s)
    s = re.sub(r"\bBM\b", lambda m: _record_audit(audit, "bm_am_label", m.group(0), "B.M."), s)
    s = re.sub(r"\bAM\b", lambda m: _record_audit(audit, "bm_am_label", m.group(0), "A.M."), s)

    return s


def normalize_years_and_dates(text: str, audit: Optional[List[Dict[str, str]]] = None) -> str:
    """Convert all calendar years, decades, year ranges, and BCE/CE dates into spoken English words."""
    s = text

    s = re.sub(
        r"\bMSC2020\b",
        lambda m: _record_audit(audit, "catalog_year", m.group(0), "M.S.C. twenty twenty"),
        s,
    )
    s = re.sub(
        r"\bafp-2026\b",
        lambda m: _record_audit(audit, "catalog_year", m.group(0), "A.F.P. twenty twenty-six"),
        s,
    )

    # 1. Explicit BCE dates
    def _bce(m):
        n = int(m.group(1))
        return _record_audit(audit, "bce_date", m.group(0), f"{int_to_cardinal(n)} B.C.E.")

    s = re.sub(r"\b(\d{1,4})\s*BCE\b", _bce, s)

    # 2. Explicit CE dates
    def _ce(m):
        y = int(m.group(1))
        return _record_audit(audit, "ce_date", m.group(0), f"{year_to_words(y)} C.E.")

    s = re.sub(r"\b(\d{1,4})\s*CE\b", _ce, s)

    # 3. Decades (1810s, 1970s, 2020s)
    def _decade(m):
        return _record_audit(audit, "decade", m.group(0), decade_to_words(int(m.group(1))))

    s = re.sub(r"(?<!\d,)(?<!\d)\b((?:1[1-9]|20)\d0)s\b(?!,\d)(?!\d)", _decade, s)

    # 4. Year ranges ("1994–1995", "1628–1872", "1591 to 1637")
    def _year_range(m):
        y1, y2 = int(m.group(1)), int(m.group(2))
        return _record_audit(audit, "year_range", m.group(0), f"{year_to_words(y1)} to {year_to_words(y2)}")

    s = re.sub(
        r"(?<!\d,)(?<!\d)\b(1[1-9]\d{2}|20\d{2})\s*(?:--|–|-|\bto\b)\s*(1[1-9]\d{2}|20\d{2})\b(?!,\d)(?!\d)",
        _year_range,
        s,
    )

    # 5. Standalone 4-digit calendar years (1100..2099)
    year_pat = re.compile(r"(?<!\d,)(?<!\d)\b(1[1-9]\d{2}|20\d{2})\b(?!,\d)(?!\d)")

    def _single_year(m):
        y = int(m.group(1))
        start, end = m.span()
        before_ctx = s[max(0, start - 28) : start].lower()
        after_ctx = s[end : min(len(s), end + 28)].lower()

        has_date_prefix = re.search(rf"\b{DATE_PREFIXES}\s+$", before_ctx) is not None
        followed_by_qty = re.match(rf"^\s+(?:{QUANTITY_NOUNS})\b", after_ctx) is not None
        if followed_by_qty and not has_date_prefix:
            return m.group(0)

        return _record_audit(audit, "calendar_year", m.group(0), year_to_words(y))

    s = year_pat.sub(_single_year, s)
    return s


def normalize_numbers(text: str, audit: Optional[List[Dict[str, str]]] = None) -> str:
    """Convert remaining comma-formatted cardinals, decimals, ordinals, Part numerals, and integers into words."""
    s = text

    roman_map = {"I": "One", "II": "Two", "III": "Three", "IV": "Four", "V": "Five"}
    s = re.sub(r"\bParts\s+I,\s+II,\s+and\s+III\b", "Parts One, Two, and Three", s)
    s = re.sub(r"\bVolumes\s+I[–-]III\b", "Volumes One through Three", s)
    s = re.sub(r"\bVolumes\s+I[–-]IV\b", "Volumes One through Four", s)
    s = re.sub(
        r"\b(Part|Volume|Office|Foundations)\s+(V|IV|III|II|I)\b",
        lambda m: f"{m.group(1)} {roman_map[m.group(2)]}",
        s,
    )

    # Percentage ranges like "69%–100%" or "69% to 100%"
    s = re.sub(r"(\d+(?:\.\d+)?)%\s*(?:--|–|-)\s*(\d+(?:\.\d+)?)%", r"\1 percent to \2 percent", s)
    s = re.sub(r"(\d+(?:\.\d+)?)%", r"\1 percent", s)

    # Compound hyphenated comma-cardinals like "50,000-line"
    def _hyphen_comma_num(m):
        n = int(m.group(1).replace(",", ""))
        repl = f"{int_to_cardinal(n).replace(' ', '-')}-{m.group(2)}"
        return _record_audit(audit, "cardinal_compound", m.group(0), repl)

    s = re.sub(r"\b(\d{1,3}(?:,\d{3})+)-([A-Za-z]+)\b", _hyphen_comma_num, s)

    # Comma-formatted cardinals
    def _comma_cardinal(m):
        n = int(m.group(0).replace(",", ""))
        return _record_audit(audit, "cardinal_comma", m.group(0), int_to_cardinal(n))

    s = re.sub(r"(?<!\d)\d{1,3}(?:,\d{3})+(?!\d)", _comma_cardinal, s)

    # Decimals
    def _decimal(m):
        whole = int_to_cardinal(int(m.group(1)))
        frac_digits = " ".join(ONES[int(d)] for d in m.group(2))
        return _record_audit(audit, "decimal", m.group(0), f"{whole} point {frac_digits}")

    s = re.sub(r"\b(\d+)\.(\d+)\b", _decimal, s)

    # Explicit ordinal suffixes (1st, 2nd, 3rd, 21st)
    def _ordinal(m):
        n = int(m.group(1))
        repl = ORDINALS.get(n, int_to_cardinal(n) + "th")
        return _record_audit(audit, "ordinal", m.group(0), repl)

    s = re.sub(r"\b(\d+)(?:st|nd|rd|th)\b", _ordinal, s)

    # Plural digits & dimension tags
    s = re.sub(r"\b0s\b", "zeros", s)
    s = re.sub(r"\b1s\b", "ones", s)
    s = re.sub(r"\b2s\b", "twos", s)
    s = re.sub(r"\b1D\b", "one-dimensional", s)
    s = re.sub(r"\b2D\b", "two-dimensional", s)
    s = re.sub(r"\b3D\b", "three-dimensional", s)

    # Numeric hyphenated modifiers ("100-line", "0-cell", "3-adic")
    s = re.sub(
        r"\b(\d+)-([A-Za-z]+)\b",
        lambda m: f"{int_to_cardinal(int(m.group(1))).replace(' ', '-')}-{m.group(2)}",
        s,
    )

    # Coefficient-attached algebraic tokens ("3z", "2x", "11D")
    s = re.sub(r"\b(\d+)D\b", lambda m: f"{int_to_cardinal(int(m.group(1)))}-dimensional", s)
    s = re.sub(r"\b(\d+)([A-Za-z]+)\b", lambda m: f"{int_to_cardinal(int(m.group(1)))} {m.group(2)}", s)

    # Remaining standalone integers
    s = re.sub(r"\b\d+\b", lambda m: int_to_cardinal(int(m.group(0))), s)

    # Alphanumeric benchmarks / regime codes containing embedded digits ("miniF2F", "R2M")
    s = re.sub(r"\bminiF2F\b", "mini F-two-F", s)
    s = re.sub(
        r"\b([A-Za-z]+)(\d+)([A-Za-z]+)\b",
        lambda m: f"{m.group(1)}-{int_to_cardinal(int(m.group(2))).replace(' ', '-')}-{m.group(3)}",
        s,
    )

    # Alphanumeric leftovers ("K0", "Q6", "Lean4")
    s = re.sub(r"\b([A-Za-z]+)(\d+)\b", lambda m: f"{m.group(1)} {int_to_cardinal(int(m.group(2)))}", s)

    return s


def normalize_for_tts(text: str, audit: Optional[List[Dict[str, str]]] = None) -> str:
    """
    Full deterministic text normalizer prior to TTS phonemization.
    Order is load-bearing:
      0. Audio hygiene ('zero-sorry' -> 'sorry-free')
      1. BM/AM coordinates & wall-clock times (so 1400 BM / 2325 BM never trigger year rules)
      2. Calendar years, decades, year ranges, BCE/CE dates
      3. Comma-formatted cardinals, decimals, ordinals, and all remaining numbers
    """
    s = normalize_hygiene(text, audit=audit)
    s = normalize_bm_am(s, audit=audit)
    s = normalize_years_and_dates(s, audit=audit)
    s = normalize_numbers(s, audit=audit)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([,.;:?!)])", r"\1", s)
    s = re.sub(r"((?:[A-Z]\.){2,4})\.", r"\1", s)
    return s
