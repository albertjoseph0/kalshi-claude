from __future__ import annotations

import math


def _erfinv_winitzki(x: float) -> float:
    # Winitzki approximation (max abs error ~2e-3). Good enough for a scaffold.
    if x <= -1.0:
        return float("-inf")
    if x >= 1.0:
        return float("inf")
    a = 0.147
    sgn = -1.0 if x < 0 else 1.0
    ln = math.log(1.0 - x * x)
    t1 = 2.0 / (math.pi * a) + ln / 2.0
    inside = t1 * t1 - ln / a
    return sgn * math.sqrt(max(0.0, math.sqrt(max(0.0, inside)) - t1))


def taleb_binary_value(*, y0: float, s: float, tau_years: float, threshold: float = 0.5) -> float:
    """
    Taleb (2017) style arbitrage-consistent binary “value” given:
      y0: current estimate in [0,1]
      s: annualized volatility proxy for y (domain-specific; must be calibrated)
      tau_years: time to expiry in years
    This is NOT plug-and-play alpha without calibration and proper timestamping.
    """
    y0 = min(1.0 - 1e-9, max(1e-9, float(y0)))
    if s <= 0 or tau_years <= 0:
        return y0

    # Equation (2) approximation for sigma, translated from paper notation.
    inv = _erfinv_winitzki(2.0 * y0 - 1.0)
    numerator = 2.0 * math.pi * (s * s) * math.exp(2.0 * inv * inv) + 1.0
    sigma = math.sqrt(max(0.0, math.log(numerator))) / (math.sqrt(2.0) * math.sqrt(tau_years))

    l = _erfinv_winitzki(2.0 * threshold - 1.0)
    e = math.exp(sigma * sigma * tau_years)
    denom = math.sqrt(max(1e-12, math.exp(2.0 * sigma * sigma * tau_years) - 1.0))
    z = (l - inv * e) / denom
    p = 0.5 * math.erfc(z)
    return min(1.0 - 1e-9, max(1e-9, p))

