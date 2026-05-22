from dataclasses import dataclass
from typing import Literal

OptionType = Literal["call", "put"]


@dataclass(frozen=True)
class OptionParams:
    """Inputs for a European option under the Black-Scholes model.

    All rates and volatility are annualized decimals.
    Example: 5% risk-free rate -> 0.05, 20% volatility -> 0.20.
    """

    spot: float
    strike: float
    maturity: float
    risk_free_rate: float
    volatility: float
    option_type: OptionType = "call"
    dividend_yield: float = 0.0

    def validate(self) -> None:
        if self.spot <= 0:
            raise ValueError("spot must be positive")
        if self.strike <= 0:
            raise ValueError("strike must be positive")
        if self.maturity <= 0:
            raise ValueError("maturity must be positive")
        if self.volatility <= 0:
            raise ValueError("volatility must be positive")
        if self.option_type not in {"call", "put"}:
            raise ValueError("option_type must be 'call' or 'put'")
