from pathlib import Path

import pandas as pd

from src.options_engine import (
    OptionParams,
    analytic_greeks,
    black_scholes_price,
    implied_volatility,
    monte_carlo_price,
)
from src.options_engine.plots import (
    plot_mc_convergence,
    plot_price_vs_maturity,
    plot_price_vs_strike,
    plot_price_vs_volatility,
)


def main() -> None:
    params = OptionParams(
        spot=100,
        strike=105,
        maturity=1.0,
        risk_free_rate=0.05,
        volatility=0.20,
        option_type="call",
        dividend_yield=0.00,
    )

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    bs_price = black_scholes_price(params)
    mc_result = monte_carlo_price(params, simulations=100_000, seed=7)
    greeks = analytic_greeks(params)
    iv = implied_volatility(bs_price, params)

    summary = pd.DataFrame(
        [
            {"metric": "Black-Scholes Price", "value": bs_price},
            {"metric": "Monte Carlo Price", "value": mc_result["price"]},
            {"metric": "Monte Carlo Standard Error", "value": mc_result["standard_error"]},
            {"metric": "Implied Volatility", "value": iv},
            {"metric": "Delta", "value": greeks["delta"]},
            {"metric": "Gamma", "value": greeks["gamma"]},
            {"metric": "Theta Daily", "value": greeks["theta_daily"]},
            {"metric": "Vega per 1%", "value": greeks["vega_per_1pct"]},
            {"metric": "Rho per 1%", "value": greeks["rho_per_1pct"]},
        ]
    )

    print("\nOptions Pricing Engine Demo\n")
    print(summary.to_string(index=False))

    summary.to_csv(output_dir / "pricing_summary.csv", index=False)

    plot_price_vs_volatility(params, output_dir / "price_vs_volatility.png")
    plot_price_vs_maturity(params, output_dir / "price_vs_maturity.png")
    plot_price_vs_strike(params, output_dir / "price_vs_strike.png")
    _, convergence = plot_mc_convergence(params, output_dir / "mc_convergence.png")
    convergence.to_csv(output_dir / "mc_convergence.csv", index=False)

    print("\nGenerated files in outputs/:")
    for file in sorted(output_dir.iterdir()):
        print(f"- {file}")


if __name__ == "__main__":
    main()
