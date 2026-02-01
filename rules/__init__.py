"""
Allocation rules for the Capital Allocation Agent.

Modules:
- base_rules: Core risk limits and portfolio heat constraints
- regime_adjustments: Regime-based scaling of risk parameters
- drawdown_controls: Drawdown-threshold-triggered risk reduction
"""

from rules.base_rules import apply_base_rules
from rules.regime_adjustments import apply_regime_adjustments
from rules.drawdown_controls import apply_drawdown_controls

__all__ = [
    "apply_base_rules",
    "apply_regime_adjustments",
    "apply_drawdown_controls",
]
