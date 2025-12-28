from __future__ import annotations

from typing import Callable, Tuple

import numpy as np
import matplotlib.pyplot as plt

# SciPy для перевірки (quad). Якщо SciPy не встановлено — просто пропустимо цей блок.
try:
    import scipy.integrate as spi
except ImportError:
    spi = None


def f(x: np.ndarray | float) -> np.ndarray | float:
    """Функція для інтегрування."""
    return x**2


def monte_carlo_integral(
    func: Callable[[np.ndarray], np.ndarray],
    a: float,
    b: float,
    n_samples: int = 200_000,
    seed: int = 42,
) -> float:
    """Оцінка визначеного інтеграла методом Монте-Карло (через середнє значення)."""
    rng = np.random.default_rng(seed)
    x = rng.uniform(a, b, size=n_samples)
    return (b - a) * float(np.mean(func(x)))


def analytic_integral_x2(a: float, b: float) -> float:
    """Аналітичний інтеграл для f(x)=x^2: ∫ x^2 dx = (b^3 - a^3)/3."""
    return (b**3 - a**3) / 3.0


def quad_integral(func: Callable[[float], float], a: float, b: float) -> Tuple[float, float] | None:
    """Перевірка через scipy.integrate.quad (якщо SciPy доступний)."""
    if spi is None:
        return None
    res, err = spi.quad(func, a, b)
    return float(res), float(err)


def plot_area_under_curve(a: float, b: float) -> None:
    """Графік f(x) і заштрихована область інтегрування."""
    x = np.linspace(a - 0.5, b + 0.5, 400)
    y = f(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, linewidth=2)

    ix = np.linspace(a, b, 200)
    iy = f(ix)
    ax.fill_between(ix, iy, alpha=0.3)

    ax.axvline(x=a, linestyle="--")
    ax.axvline(x=b, linestyle="--")
    ax.set_title(f"Графік інтегрування f(x) = x^2 від {a} до {b}")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True)
    plt.show()


def main() -> None:
    a = 0.0
    b = 2.0

    # 1) Графік
    plot_area_under_curve(a, b)

    # 2) Монте-Карло
    n = 200_000
    mc = monte_carlo_integral(f, a, b, n_samples=n, seed=42)

    # 3) Аналітичне значення
    an = analytic_integral_x2(a, b)

    # 4) Перевірка через quad (якщо є SciPy)
    quad_res = quad_integral(lambda x: x**2, a, b)

    print("Завдання 2: інтеграл методом Монте-Карло")
    print("-" * 60)
    print(f"Функція: f(x) = x^2, межі: [{a}; {b}]")
    print(f"Монте-Карло: N = {n}")
    print(f"Оцінка інтеграла (MC):        {mc:.10f}")
    print(f"Аналітичне значення:          {an:.10f}")
    print(f"Абсолютна похибка (MC vs ан): {abs(mc - an):.10f}")
    print()

    if quad_res is None:
        print("[i] SciPy не встановлено — перевірка quad пропущена.")
    else:
        q, q_err = quad_res
        print("Перевірка через scipy.integrate.quad")
        print("-" * 60)
        print(f"quad:                         {q:.10f}")
        print(f"Оцінка похибки quad:          {q_err:.2e}")
        print(f"Абсолютна похибка (MC vs quad): {abs(mc - q):.10f}")


if __name__ == "__main__":
    main()