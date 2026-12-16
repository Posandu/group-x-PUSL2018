import random
from fractions import Fraction
from math import perm


def exact_probability(group_size):
    return 1 - Fraction(perm(365, group_size), 365 ** group_size)


def simulate(group_size, trials):
    shared = 0
    for _ in range(trials):
        birthdays = random.choices(range(365), k=group_size)
        if len(set(birthdays)) < group_size:
            shared += 1
    return shared


def main():
    probability = exact_probability(23)
    print(f"Ways all 23 birthdays are different: {perm(365, 23)}")
    print(f"Exact probability for 23 people: {probability} ({float(probability):.6f})")

    shared = simulate(23, 500)
    print(f"500-trial simulation for 23 people: {shared}/500 = {shared / 500:.3f}")

    group_size = 1
    while exact_probability(group_size) <= Fraction(1, 2):
        group_size += 1
    print(f"Smallest group with exact probability above 0.5: {group_size}")

    trials = 100000
    for size in (group_size - 1, group_size):
        shared = simulate(size, trials)
        exact = float(exact_probability(size))
        print(f"{size} people: exact {exact:.6f}, simulated {shared}/{trials} = {shared / trials:.6f}")


if __name__ == "__main__":
    main()
