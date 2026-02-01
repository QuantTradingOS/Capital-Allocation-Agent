"""
Drawdown controls — reduce or halt risk when drawdown thresholds are breached.

Uses drawdown_thresholds from config (warning, critical, hard_stop) to
determine risk_mode and scaling of allocation.
"""

from __future__ import annotations

from typing import Any


def apply_drawdown_controls(
    allocation_state: dict[str, Any],
    portfolio_metrics: dict[str, Any],
    config: dict[str, Any],
) -> dict[str, Any]:
    """
    Apply drawdown-based risk reduction or halt.

    Compares current drawdown to warning/critical/hard_stop thresholds.
    Sets risk_mode (normal, reduced, halt, emergency) and adjusts
    position_size_multiplier accordingly.

    Args:
        allocation_state: Current allocation state from prior rules.
        portfolio_metrics: Contains 'drawdown' (fraction of peak equity).
        config: Loaded config with drawdown_thresholds.

    Returns:
        Updated allocation state with drawdown controls applied.
    """
    raise NotImplementedError("Stub: implement drawdown control logic.")
