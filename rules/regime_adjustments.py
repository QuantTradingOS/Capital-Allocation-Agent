"""
Regime adjustments — scale risk parameters by market regime.

Applies regime_multipliers from config to base risk based on regime
classification from Market Regime Agent.
"""

from __future__ import annotations

from typing import Any


def apply_regime_adjustments(
    allocation_state: dict[str, Any],
    market_regime: dict[str, Any],
    config: dict[str, Any],
) -> dict[str, Any]:
    """
    Scale allocation by regime multipliers (trending, ranging, volatile, unknown).

    Multiplies max_risk_per_trade and position_size_multiplier by the
    configured regime_multipliers[regime] value.

    Args:
        allocation_state: Current allocation state from prior rules.
        market_regime: Regime object with 'regime' and optionally 'confidence'.
        config: Loaded config with regime_multipliers map.

    Returns:
        Updated allocation state with regime scaling applied.
    """
    raise NotImplementedError("Stub: implement regime adjustment logic.")
