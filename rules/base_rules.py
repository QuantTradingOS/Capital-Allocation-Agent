"""
Base allocation rules — core risk limits and portfolio heat constraints.

Applies fundamental constraints: max risk per trade, max portfolio heat,
and execution discipline gating.
"""

from __future__ import annotations

from typing import Any


def apply_base_rules(
    inputs: dict[str, Any],
    config: dict[str, Any],
) -> dict[str, Any]:
    """
    Apply base risk rules: per-trade limits, portfolio heat cap, execution score.

    Enforces configurable base_risk_per_trade and max_portfolio_heat from config.
    Gates allocation when execution_discipline_score is below min_execution_score.

    Args:
        inputs: Validated inputs (market_regime, portfolio_metrics, execution_score).
        config: Loaded config (base_risk_per_trade, max_portfolio_heat, etc.).

    Returns:
        Partial allocation state with base limits applied.
    """
    raise NotImplementedError("Stub: implement base rule application.")
