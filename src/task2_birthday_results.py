import csv
import os

from task2_birthday import exact_probability, simulate

OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "birthday_results.csv")


def main():
    results = []

    #Run the simulation for 22 & 23 people
    for size in (22, 23):
        exact = float(exact_probability(size))
        for trials in (500, 100000):
            shared = simulate(size, trials)
            simulated = shared / trials
            results.append([size, trials, shared, round(simulated, 6), round(exact, 6), round(abs(exact - simulated), 6)])

    #Save the results to a csv
    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Group Size", "Trials", "Shared Birthdays", "Simulated Probability", "Exact Probability", "Difference"])
        writer.writerows(results)

    #Display the results
    for row in results:
        print(row)

    print("\nResults saved to birthday_results.csv!")


if __name__ == "__main__":
    main()
