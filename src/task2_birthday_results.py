from csv import writer
import csv
from task2_birthday import exact_probability, simulate

results = []

#Run the simulation for 22 & 23 people
for size in (22, 23):
    exact = float(exact_probability(size))

    for trials in (500, 100000):
        shared = simulate(size, trials)
        simulated = shared / trials

        difference = abs(exact - simulated)

        results.append([size, trials, shared, round(simulated, 6), round(exact, 6), round(difference, 6)])

#Save the results to a csv
with open("data/birthday_results.csv", "w") as file:
    writer = csv.writer(file)

    writer.writerow(["Group Size", "Trials", "Shared Birthdays", "Simulated Probability", "Exact Probability", "Difference"])

    writer.writerows(results)

#Display the results
for row in results:
    print(row)

print("\nResults saved to birthday_results.csv!") 