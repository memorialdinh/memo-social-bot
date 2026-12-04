"""Numbers for a "Buyer Math" carousel (Memo, Dec 4 2026: twice a week).

Runs a monthly principal-and-interest budget backwards into a loan amount and
purchase prices, plus what that payment pays down vs. the same rent over 5 years.

  python3 tools/buyer_math.py 4000 6.25
      4000 = monthly principal & interest budget, 6.25 = 30-yr fixed rate (%),
      taken TODAY from Freddie Mac PMMS (freddiemac.com/pmms).

Every figure is an estimate; the carousel must say so.
"""
from __future__ import annotations

import sys

FHA_UFMIP = 0.0175   # HUD up-front mortgage insurance premium, financed into the loan


def loan_for(payment: float, rate_pct: float, years: int = 30) -> float:
    r, n = rate_pct / 100 / 12, years * 12
    return payment * (1 - (1 + r) ** -n) / r


def principal_paid(loan: float, payment: float, rate_pct: float, months: int) -> float:
    r, bal = rate_pct / 100 / 12, loan
    for _ in range(months):
        bal -= payment - bal * r
    return loan - bal


def main(payment: float, rate: float):
    loan = loan_for(payment, rate)
    conv10 = loan / 0.90
    conv20 = loan / 0.80
    fha = (loan / (1 + FHA_UFMIP)) / 0.965
    paid5 = principal_paid(loan, payment, rate, 60)
    r = lambda x, k=1000: round(x / k) * k  # noqa: E731
    print(f"Budget (P&I):        ${payment:,.0f}/mo at {rate:.2f}% 30-yr fixed")
    print(f"Loan it supports:    ${loan:,.0f}")
    print(f"Price, 20% down:     ~${r(conv20):,.0f}  (down ${r(conv20 - loan):,.0f})")
    print(f"Price, 10% down:     ~${r(conv10):,.0f}  (down ${r(conv10 - loan):,.0f}; PMI extra)")
    print(f"Price, 3.5% FHA:     ~${r(fha):,.0f}  (UFMIP {FHA_UFMIP*100:.2f}% financed; monthly MIP extra; check HUD county limit)")
    print(f"Principal paid, 5 yrs: ${paid5:,.0f}")
    print(f"Same amount as rent, 5 yrs: ${payment * 60:,.0f}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(float(sys.argv[1]), float(sys.argv[2]))
