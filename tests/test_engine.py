from dataclasses import replace

from src.options_engine import OptionParams, analytic_greeks, black_scholes_price, implied_volatility


def test_black_scholes_call_price_known_case():
    params = OptionParams(
        spot=100,
        strike=100,
        maturity=1,
        risk_free_rate=0.05,
        volatility=0.20,
        option_type="call",
    )
    assert round(black_scholes_price(params), 4) == 10.4506


def test_put_call_prices_are_positive():
    call_params = OptionParams(100, 105, 1, 0.05, 0.20, "call")
    put_params = replace(call_params, option_type="put")
    assert black_scholes_price(call_params) > 0
    assert black_scholes_price(put_params) > 0


def test_greeks_have_expected_keys():
    params = OptionParams(100, 105, 1, 0.05, 0.20, "call")
    greeks = analytic_greeks(params)
    assert "delta" in greeks
    assert "gamma" in greeks
    assert "theta_daily" in greeks
    assert "vega_per_1pct" in greeks
    assert "rho_per_1pct" in greeks


def test_implied_vol_returns_original_volatility():
    params = OptionParams(100, 105, 1, 0.05, 0.20, "call")
    price = black_scholes_price(params)
    iv = implied_volatility(price, params)
    assert abs(iv - 0.20) < 1e-6
