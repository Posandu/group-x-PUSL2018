import math
import random


def shoot_arrows(n):
    hits = 0
    bullseye_hits = 0
    for _ in range(n):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x**2 + y**2 <= 1:
            hits += 1
        if x**2 + y**2 <= 0.25:
            bullseye_hits += 1
    return hits, bullseye_hits


def main():
    n = 100000
    hits, bullseye_hits = shoot_arrows(n)

    print(f"Target r = 1m: P(hit) = {hits / n} (theory {math.pi / 4:.6f}), pi = {4 * hits / n}")
    print(f"Bullseye r = 0.5m: P(hit) = {bullseye_hits / n} (theory {math.pi / 16:.6f}), pi = {16 * bullseye_hits / n}")


if __name__ == "__main__":
    main()
