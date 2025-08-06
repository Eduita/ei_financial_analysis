
from dataclasses import dataclass

@dataclass
class SimulationConfig:
    initial_cash: float
    years: int
    steps_per_year: int
    simulations: int
    mu: float
    sigma: float
    theta: float
    bond_rate: float
    start_price: float
    strategy: str
    n_investments: int
    weight_range: tuple
