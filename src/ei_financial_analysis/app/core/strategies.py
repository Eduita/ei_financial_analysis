
import numpy as np

class Strategy:
    def run(self, prices: np.ndarray, initial_cash: float) -> float:
        raise NotImplementedError

class LumpSum(Strategy):
    def run(self, prices, initial_cash):
        shares = initial_cash / prices[0]
        return shares * prices[-1]

class DCA(Strategy):
    def __init__(self, n_investments):
        self.n = n_investments

    def run(self, prices, initial_cash):
        shares = 0
        cash_per = initial_cash / self.n
        for i in range(self.n):
            day = int(i * len(prices) / self.n)
            shares += cash_per / prices[day]
        return shares * prices[-1]
