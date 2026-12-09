#!/usr/bin/env python3
"""Deterministic generator for The First $1,000 Playbook (make.fun program/v1)."""

import math
from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 900

# Core unit-economics parameters (verified against 7-day cash-in-hand settlement)
BATCH_SIZE = 15
MORNING_RELOAD_DAYS = 3
TOTAL_PROSPECTS = BATCH_SIZE * (1 + MORNING_RELOAD_DAYS)
BUYERS = 3
MISSES_OR_NOS = TOTAL_PROSPECTS - BUYERS
FAIL_PCT = round((MISSES_OR_NOS / TOTAL_PROSPECTS) * 100)

UNIT_PRICE = 375
DEPOSIT = 185
LAUNCH_BALANCE = UNIT_PRICE - DEPOSIT
GROSS_REVENUE = BUYERS * UNIT_PRICE

# Worst-case Square online invoice fee (3.3% + $0.30 per payment) across 2 payments/buyer
SQUARE_RATE = 0.033
SQUARE_FIXED = 0.30
MAX_CARD_FEES = math.ceil(
    BUYERS * (DEPOSIT * SQUARE_RATE + SQUARE_FIXED)
    + BUYERS * (LAUNCH_BALANCE * SQUARE_RATE + SQUARE_FIXED)
)
AI_CREDITS = 15  # Funded from sale 1's upfront deposit
NET_PROFIT = GROSS_REVENUE - MAX_CARD_FEES - AI_CREDITS


def build_playbook() -> str:
    """Build the concise, newcomer-ready 7-day AI-agent playbook."""
    return (
        f"Open Google Maps now: list {BATCH_SIZE} plumbers, roofers, or auto shops with 15+ reviews, "
        "no site or broken mobile page. "
        "Net $1,000 in 7 days with a free AI agent ($0 start, no audience, Cloudflare Pages).\n\n"
        f"Day 1 ramp (4 hrs, $0): agent audits sites, builds 1 quote template and batch script, "
        f"hosting {BATCH_SIZE} previews with flaw pitches. "
        f"Days 2-5 (4 hrs/day): add {BATCH_SIZE} shops, re-run 15 min/day Days 3-5 ({TOTAL_PROSPECTS} total); "
        f"visit or call {BATCH_SIZE}/day showing previews on your phone or by email. "
        f"Sell site, Google profile fix, and 3 saved missed-call replies for ${UNIT_PRICE} "
        f"(${DEPOSIT} upfront, ${LAUNCH_BALANCE} once live; 1 job pays 3x; buyer pays $12 domain). "
        f"{FAIL_PCT}% fail: {MISSES_OR_NOS} misses or nos, {BUYERS} buyers.\n\n"
        "Launch in 24 hrs (<1 hr agent edits, domain setup). "
        "Collect by Day 6: cash or instant bank transfer (0%, same day) or Square "
        "(3.3%+$0.30, next day; skip Stripe 7-14d hold). "
        f"Day 7 net: {BUYERS} x ${UNIT_PRICE} = ${GROSS_REVENUE:,} "
        f"- ${MAX_CARD_FEES} fees - ${AI_CREDITS} AI credits (from sale 1) = ${NET_PROFIT:,}."
    )


def validate_playbook(text: str) -> bytes:
    """Enforce make.fun gate caps and internal arithmetic invariants."""
    if not text or not text.strip():
        raise ValueError("Playbook text must not be empty or whitespace-only.")
    if "\r" in text or not text.isascii():
        raise ValueError("Playbook must be clean LF-only ASCII UTF-8 text.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Playbook exceeds {MAX_CHARS} characters: {len(text)}")
    if MISSES_OR_NOS + BUYERS != TOTAL_PROSPECTS or FAIL_PCT != 95:
        raise ValueError("Prospect funnel arithmetic mismatch.")
    if DEPOSIT + LAUNCH_BALANCE != UNIT_PRICE or NET_PROFIT < 1000:
        raise ValueError("Unit-economics arithmetic does not clear $1,000 net.")
    raw = text.encode("utf-8")
    if len(raw) != len(text):
        raise ValueError("UTF-8 byte length diverged from character length.")
    return raw


def main() -> None:
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT
    raw = validate_playbook(build_playbook())
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(raw)


if __name__ == "__main__":
    main()
