"""One competition quote; the constraints in the sizing example are illustrative."""
from decimal import Decimal as D
import numpy as np
from sizing import Scenarios, optimise


def quote():
    fair = (D("0.961") + D("0.963")) / 2
    ask = D("0.915")
    return fair, ask, fair - ask


def paper_stake(fair, ask):
    scenarios = Scenarios(n=12000, seed=17)
    winners = scenarios.winners("illustrative-race", ["D", "R"], [fair, 1-fair], 0.5)
    stake, result = optimise(np.ones(scenarios.n), (winners == 0)[:, None],
                             np.array([ask]), [np.array([0])], [0.03],
                             [0.02], budget=0.10, gamma=10)
    if result is None or not result.success:
        raise RuntimeError("Scenario optimizer did not converge")
    return float(stake[0])


if __name__ == "__main__":
    fair, ask, edge = quote()
    print(f"Reference: {100*fair:.1f}c | Ask: {100*ask:.1f}c | Estimated edge: {100*edge:.1f}c")
    print(f"Illustrative stake, 2% contract cap: {paper_stake(float(fair), float(ask)):.2%} of equity")
