"""
Sample run — demonstrates Capital Allocation Agent instantiation and invocation.

Uses mock data to show how the agent would be called in a production pipeline.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Allow import from project root
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from agent import CapitalAllocationAgent


def main() -> None:
    """Instantiate agent and demonstrate invocation with mock data."""
    agent = CapitalAllocationAgent(config_path=str(ROOT / "config.yaml"))

    # Mock inputs from upstream agents
    market_regime = {"regime": "trending", "confidence": 0.85}
    portfolio_metrics = {
        "current_pnl": 12500.0,
        "portfolio_heat": 0.12,
        "drawdown": 0.02,
        "open_positions": 5,
        "total_exposure": 450000.0,
    }
    execution_score = 0.92

    # Load inputs (stub will raise NotImplementedError until implemented)
    try:
        agent.load_inputs(
            market_regime=market_regime,
            portfolio_metrics=portfolio_metrics,
            execution_score=execution_score,
        )
        decision = agent.generate_decision()
        print("Allocation decision:", decision)
    except NotImplementedError:
        print("Agent stubs not yet implemented. Intended API demonstrated.")


if __name__ == "__main__":
    main()
