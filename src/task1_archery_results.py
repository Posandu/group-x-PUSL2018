import csv
import os

from task1_archery import shoot_arrows

TRIAL_SIZES = [1000, 10000, 100000, 1000000]
RUNS = 10
OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "archery_results.csv")


def main():
    rows = []
    for n in TRIAL_SIZES:
        for run in range(1, RUNS + 1):
            hits, bullseye_hits = shoot_arrows(n)
            p = hits / n
            bullseye_p = bullseye_hits / n
            pi_estimate = round(4 * p, 6)
            bullseye_pi_estimate = round(16 * bullseye_p, 6)

            rows.append([n, run, hits, n - hits, p, pi_estimate,
                         bullseye_hits, n - bullseye_hits, bullseye_p, bullseye_pi_estimate])
            print(f"N = {n}, run {run}: pi = {pi_estimate}, bullseye pi = {bullseye_pi_estimate}")

    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["N", "Run", "Hits", "Misses", "Estimated_Probability", "Estimated_Pi",
                         "Bullseye_Hits", "Bullseye_Misses", "Bullseye_Probability", "Bullseye_Estimated_Pi"])
        writer.writerows(rows)


if __name__ == "__main__":
    main()
