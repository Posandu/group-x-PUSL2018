# Bonus Investigation: Birthday Probability Across Group Sizes

## 1. Aim

In this extra section, we looked at how the probability of a shared birthday changes when the group size goes up. Instead of only checking 23 people, we calculated the exact probability for group sizes from 10 to 50. This shows how quickly the probability rises and where it goes past 0.5.

## 2. Method

We used the same exact formula from Task 2 for n people:

P(shared) = 1 - [365! / ((365 - n)! × 365^n)]

We calculated this for n = 10, 15, 20, 23, 30, 40 and 50.

## 3. Results

| Group Size (n) | Exact Probability |
|---:|---:|
| 10 | 0.116948 |
| 15 | 0.252901 |
| 20 | 0.411438 |
| 23 | 0.507297 |
| 30 | 0.706316 |
| 40 | 0.891232 |
| 50 | 0.970374 |

## 4. Analysis and Discussion

- With 10 people, the chance is only about 11.69%.
- With 20 people, it is around 41.14%, which is still below 0.5.
- With 23 people, it reaches 50.73%, confirming that 23 is the smallest group size above 50%.
- With 30 people, it goes up to about 70.63%.
- With 40 people, it is about 89.12%.
- With 50 people, it is about 97.04%, so a shared birthday is almost certain.

The probability goes up so fast because the number of pairs increases quickly. The number of pairs is n × (n - 1) / 2. For 23 people there are 253 pairs, and for 50 people there are 1,225 pairs. Even though each pair only has a 1 in 365 chance of matching, having so many pairs makes at least one match very likely.

### Quick approximation check

We can also check this with a simple approximation. For small groups, the probability of no match can be estimated as:

P(no match) ≈ e^(-n(n - 1) / (2 × 365))

For n = 23:

n(n - 1) / (2 × 365) = (23 × 22) / 730 ≈ 0.69315  
P(no match) ≈ e^(-0.69315) ≈ 0.5000  
P(shared) ≈ 1 - 0.5000 = 0.5000

This is very close to the exact value of 0.507297, which explains why 23 people is roughly the 50% turning point.

## 5. Conclusion

This shows why the Birthday Problem surprises people. A group of 23 already gives more than a 50% chance of a shared birthday, and by 50 people the chance is over 97%. The results match the theoretical formula and show how fast the number of pairs builds up as the group gets bigger.