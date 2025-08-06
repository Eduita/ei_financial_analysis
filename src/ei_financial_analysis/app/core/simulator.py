
import numpy as np
import pandas as pd
from core.strategies import LumpSum, DCA
from core.config import SimulationConfig

def simulate_ou_path(start_price, mu, sigma, theta, mu_ou, steps, dt):
    X = np.zeros(steps)
    X[0] = np.log(start_price)
    for t in range(1, steps):
        dW = np.random.normal(0, np.sqrt(dt))
        X[t] = X[t-1] + theta * (mu_ou - X[t-1]) * dt + sigma * dW
    return np.exp(X)

def run_simulation(config: SimulationConfig):
    dt = 1 / config.steps_per_year
    steps = config.years * config.steps_per_year
    mu_ou = np.log(config.start_price / 2) + config.mu * config.years
    bond_final = config.initial_cash * np.exp(config.bond_rate * config.years)
    bond_return = bond_final / config.initial_cash - 1

    if config.strategy == "Lump Sum":
        strat = LumpSum()
    else:
        strat = DCA(config.n_investments)

    spy_returns = []
    for _ in range(config.simulations):
        prices = simulate_ou_path(
            config.start_price, config.mu, config.sigma, config.theta, mu_ou, steps, dt
        )
        final_value = strat.run(prices, config.initial_cash)
        spy_returns.append(final_value / config.initial_cash - 1)

    results = []
    for w in np.arange(config.weight_range[0], config.weight_range[1] + 0.001, 0.05):
        total = w * np.array(spy_returns) + (1 - w) * bond_return
        results.append({
            "SPY Weight": round(w, 2),
            "Mean Return": np.mean(total),
            "Std Dev": np.std(total),
            "Sharpe": (np.mean(total) - bond_return) / np.std(total) if np.std(total) > 0 else np.nan,
        })
    return pd.DataFrame(results)
