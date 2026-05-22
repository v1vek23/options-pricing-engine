from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .black_scholes import black_scholes_price
from .models import OptionParams
from .monte_carlo import monte_carlo_price


def _save_plot(path: str | Path) -> str:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()
    return str(path)


def plot_price_vs_volatility(params: OptionParams, output_path: str | Path) -> str:
    vols = np.linspace(0.05, 0.80, 80)
    prices = [black_scholes_price(replace(params, volatility=float(v))) for v in vols]

    plt.figure(figsize=(8, 5))
    plt.plot(vols, prices)
    plt.xlabel("Volatility")
    plt.ylabel("Option Price")
    plt.title("Option Price vs Volatility")
    plt.grid(True, alpha=0.3)
    return _save_plot(output_path)


def plot_price_vs_maturity(params: OptionParams, output_path: str | Path) -> str:
    maturities = np.linspace(0.05, 2.00, 80)
    prices = [black_scholes_price(replace(params, maturity=float(t))) for t in maturities]

    plt.figure(figsize=(8, 5))
    plt.plot(maturities, prices)
    plt.xlabel("Maturity in Years")
    plt.ylabel("Option Price")
    plt.title("Option Price vs Time to Maturity")
    plt.grid(True, alpha=0.3)
    return _save_plot(output_path)


def plot_price_vs_strike(params: OptionParams, output_path: str | Path) -> str:
    strikes = np.linspace(params.spot * 0.6, params.spot * 1.4, 80)
    prices = [black_scholes_price(replace(params, strike=float(k))) for k in strikes]

    plt.figure(figsize=(8, 5))
    plt.plot(strikes, prices)
    plt.xlabel("Strike Price")
    plt.ylabel("Option Price")
    plt.title("Option Price vs Strike")
    plt.grid(True, alpha=0.3)
    return _save_plot(output_path)


def plot_mc_convergence(
    params: OptionParams,
    output_path: str | Path,
    simulation_counts: list[int] | None = None,
) -> tuple[str, pd.DataFrame]:
    if simulation_counts is None:
        simulation_counts = [1_000, 5_000, 10_000, 25_000, 50_000, 100_000]

    theoretical = black_scholes_price(params)
    rows = []

    for sims in simulation_counts:
        result = monte_carlo_price(params, simulations=sims, seed=42)
        rows.append(
            {
                "simulations": sims,
                "monte_carlo_price": result["price"],
                "standard_error": result["standard_error"],
                "black_scholes_price": theoretical,
                "absolute_error": abs(result["price"] - theoretical),
            }
        )

    df = pd.DataFrame(rows)

    plt.figure(figsize=(8, 5))
    plt.plot(df["simulations"], df["monte_carlo_price"], marker="o", label="Monte Carlo")
    plt.axhline(theoretical, linestyle="--", label="Black-Scholes")
    plt.xlabel("Number of Simulations")
    plt.ylabel("Option Price")
    plt.title("Monte Carlo Price Convergence")
    plt.grid(True, alpha=0.3)
    plt.legend()
    return _save_plot(output_path), df
