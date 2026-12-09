#!/usr/bin/env python3
"""Deterministic generator for The First $1,000 Playbook (make.fun program/v1)."""

from decimal import Decimal
from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 900

# Core unit-economics parameters (exact Decimal arithmetic; weekend-safe 7-day settlement)
DAY1_TEST_DEMOS = 5
DAILY_DEMOS = 15
OUTREACH_DAYS = 4  # Days 2-5 (Tuesday-Friday)
TOTAL_PROSPECTS = DAILY_DEMOS * OUTREACH_DAYS
BUYERS = 3
MISSES_OR_NOS = TOTAL_PROSPECTS - BUYERS
FAIL_PCT = round((MISSES_OR_NOS / TOTAL_PROSPECTS) * 100)

UNIT_PRICE = Decimal("400")
DEPOSIT = Decimal("200")
LAUNCH_BALANCE = UNIT_PRICE - DEPOSIT
GROSS_REVENUE = BUYERS * UNIT_PRICE

# Exact Square online invoice fee (3.3% + $0.30 per $200 invoice = $6.90 exact)
PAYMENTS_PER_BUYER = 2
TOTAL_INVOICES = BUYERS * PAYMENTS_PER_BUYER
SQUARE_RATE = Decimal("0.033")
SQUARE_FIXED = Decimal("0.30")
FEE_PER_INVOICE = (DEPOSIT * SQUARE_RATE + SQUARE_FIXED).quantize(Decimal("0.01"))
MAX_CARD_FEES = (TOTAL_INVOICES * FEE_PER_INVOICE).quantize(Decimal("0.01"))
AI_CREDITS = Decimal("15")  # Funded from Sale 1's upfront deposit
NET_PROFIT = (GROSS_REVENUE - MAX_CARD_FEES - AI_CREDITS).quantize(Decimal("0.01"))


def build_playbook() -> str:
    """Build the concise, newcomer-ready 7-day AI-agent playbook."""
    return (
        "Net $1,000 in 7 days with $0 and no audience building mobile estimate calculators "
        "for local remodelers, landscapers, and HVAC shops. "
        f"Start Monday: install free Gemini CLI, open Google Maps, and save {DAY1_TEST_DEMOS} "
        "trades with 20+ reviews lacking quote tools.\n\n"
        "Day 1 earns $0 in 4 hours as your agent reads public service pages, builds an HTML "
        f"calculator emailing leads via a free form hook, and tests {DAY1_TEST_DEMOS} demos "
        f"on free Cloudflare Pages. Days 2-5, run {DAILY_DEMOS} fresh demos daily for "
        f"{TOTAL_PROSPECTS} total; call owners 8-10 AM and 3-5 PM, emailing or texting their link. "
        f"Sell it plus 2 edits for ${UNIT_PRICE}, ${DEPOSIT} upfront and ${LAUNCH_BALANCE} live, "
        f"zero logins; 1 job pays 4x. Expect {MISSES_OR_NOS} nos and {BUYERS} buyers, {FAIL_PCT}% fail.\n\n"
        f"Fund ${AI_CREDITS} API credits from Sale 1 to finish each in 1 hour. "
        "Take cash, 0% bank transfer 24/7, or Square by Thursday at 3.3%+$0.30 to clear Friday, "
        "skipping Stripe holds. "
        f"Net Day 7: ${GROSS_REVENUE:,} - ${MAX_CARD_FEES:.2f} fees "
        f"({TOTAL_INVOICES} x ${FEE_PER_INVOICE:.2f}) - ${AI_CREDITS} API = ${NET_PROFIT:,.2f}."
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
    if DEPOSIT != LAUNCH_BALANCE or DEPOSIT + LAUNCH_BALANCE != UNIT_PRICE:
        raise ValueError("Split invoice arithmetic mismatch.")
    if FEE_PER_INVOICE != Decimal("6.90") or MAX_CARD_FEES != Decimal("41.40"):
        raise ValueError("Square invoice fee calculation mismatch.")
    if NET_PROFIT != Decimal("1143.60") or NET_PROFIT < Decimal("1000"):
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
