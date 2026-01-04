import random
from collections import Counter
import matplotlib.pyplot as plt


def analytic_probabilities():
    # для двох чесних кубиків: кількість комбінацій для сум 2..12
    counts = {2:1, 3:2, 4:3, 5:4, 6:5, 7:6, 8:5, 9:4, 10:3, 11:2, 12:1}
    total = 36
    return {s: c / total for s, c in counts.items()}


def monte_carlo(n: int = 200_000):
    cnt = Counter()
    for _ in range(n):
        s = random.randint(1, 6) + random.randint(1, 6)
        cnt[s] += 1
    probs = {s: cnt[s] / n for s in range(2, 13)}
    return probs


def print_table(mc, an):
    print("Sum | MonteCarlo | Analytic | AbsDiff")
    print("--------------------------------------")
    for s in range(2, 13):
        diff = abs(mc[s] - an[s])
        print(f"{s:>3} | {mc[s]:>10.4f} | {an[s]:>8.4f} | {diff:>7.4f}")


def plot(mc, an):
    sums = list(range(2, 13))
    mc_vals = [mc[s] for s in sums]
    an_vals = [an[s] for s in sums]

    plt.figure(figsize=(9, 5))
    plt.plot(sums, mc_vals, marker="o", label="Monte Carlo")
    plt.plot(sums, an_vals, marker="s", label="Analytic")
    plt.title("Two dice sum probabilities: Monte Carlo vs Analytic")
    plt.xlabel("Sum")
    plt.ylabel("Probability")
    plt.grid(True)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    random.seed(42)
    n = 200_000
    mc = monte_carlo(n)
    an = analytic_probabilities()
    print_table(mc, an)
    plot(mc, an)
