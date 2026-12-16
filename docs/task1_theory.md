# Task 1: Archery Monte Carlo Simulation - Mathematics & Analysis

## 1. Why use a simulation ?
Instead of solving the math by hand on paper, we can simulate shooting thousands of arrows at a square board that has a round target inside it. Because each arrow lands at a random spot, this is called a random/probabilistic simulation.


### Basic rules and assumptions
- **Board size**: The square board goes from -1 to 1 on the horizontal (x) line and -1 to 1 on the vertical (y) line.
- **Fair chance**: Every spot on the square board has the same chance of getting hit.
- **Independent shots**: One arrow landing in a spot does not affect where the other arrows land.


## 2. Hit chance for the normal target (r = 1m)

### Areas of the board and target 
- **Square board area**: Each side goes from -1 to 1 m, which is a length of 2m.

$$s = 1 - (-1) = 2\text{ m}$$

$$A_{\text{board}} = s^2 = 2^2 = 4\text{ m}^2$$

- **Round target area (r = 1m)**: The circle is centered at (0,0) with a radius of r = 1m. An arrow hits inside or on the edge of the circle if its distance from the center is 1m or less.

$$x^2 + y^2 \le 1^2 = 1$$

The area of the circle is 

$$A_{\text{circle}} = \pi r^2 = \pi (1)^2 = \pi\text{ m}^2$$

### Formula for hit chance 
Since every spot on the board has the exact same chance of getting hit, the chance of hitting inside the circle is simply the circle's area divided by the square board's area.

$$P(\text{Hit}) = \frac{A_{\text{circle}}}{A_{\text{board}}} = \frac{\pi (1)^2}{2^2} = \frac{\pi}{4}$$

In decimal form using ($\pi \approx 3.14159$):

$$P(\text{Hit}) = \frac{\pi}{4} \approx 0.7854 \quad (\text{about } 78.54\%)$$


## 3. How we estimate π using arrows (r = 1m)
Imagine we are shooting $N$ arrows and $N_{\text{hit}}$ arrows land inside or on the circle ($x^2 + y^2 \le 1$).

The hit rate from the simulation is:

$$\hat{p}_{\text{hit}} = \frac{N_{\text{hit}}}{N}$$

As we shoot more and more arrows, this simulated hit rate gets closer to the true hit chance ($\frac{\pi}{4}$):

$$\frac{N_{\text{hit}}}{N} \approx \frac{\pi}{4}$$

Multiply both sides by 4 (the area of the square board) to get the formula for estimating $\pi$:

$$\hat{\pi} = 4 \cdot \frac{N_{\text{hit}}}{N} = \frac{4 N_{\text{hit}}}{N}$$


## 4. How the Task 1 Python code works
| Explanation | Python code | Role in Simulation |
| :--- | :---: | :--- |
|Pick a random $(x, y)$ spot on the board|`random.uniform(-1,1)` for `x` and `y`|Picks a random landing spot on the 2m x 2m square|
|Total arrows shot ($N$)|`N = 100000`|Sets the total number of shots to 100,000 (100k is one of the trial sizes out of 1k, 10k, 100k, 1000k used across the simulation runs)|
|Check if the arrow hit the $r = 1m$ circle|`if  x**2  +  y**2  <=  1:`|Tests if $x^2 + y^2 \le 1$|
|Counts hits and misses|`hits += 1` and `misses = N - hits`|Keeps track of total hits and misses|
|Simulated hit rate ($\frac{N_{\text{hit}}}{N}$)|`probability = hits / N`|Calculates the hit rate from the simulation|
|Exact math hit chance ($\frac{\pi}{4}$)|`math.pi / 4`|Gives the exact target value ($\approx 0.7854$) to compare against|
|Estimated $\pi$ ($4 \cdot \frac{N_{\text{hit}}}{N}$)|`estimated_pi = 4 * probability`|Multiplies the hit rate by 4 to estimate $\pi$|
|True value of $\pi$|`math.pi`|Gives the real value of $\pi$ ($\approx 3.14159$) to check the accuracy|
|Run every experiment|`task1_archery_results.py`|Runs N = 1k, 10k, 100k and 1000k, 10 times each, for both targets and saves every run to `data/archery_results.csv`|


## 5. Smaller bullseye target (r = 0.5m)
Now in this scenario, the target is a smaller bullseye of radius r = 0.5m in the center of the same 2m x 2m square board.

### New hit chance formula
Square board area (same as before): 

$$A_{\text{board}} = 2^2 = 4\text{ m}^2$$

Bullseye area (r = 0.5m): An arrow hits the bullseye if $x^2 + y^2 \le (0.5)^2 = 0.25$

Its area is:

$$A_{\text{bullseye}} = \pi (0.5)^2 = 0.25\pi = \frac{\pi}{4}\text{ m}^2$$

New hit chance: 

$$P_{\text{new}}(\text{Hit}) = \frac{A_{\text{bullseye}}}{A_{\text{board}}} = \frac{\pi / 4}{4} = \frac{\pi}{16}$$

In decimal form:

$$P_{\text{new}}(\text{Hit}) = \frac{\pi}{16} \approx 0.19635 \quad (\text{about } 19.64\%)$$

---

### New formula to estimate $\pi$
Let $N_{\text{bullseye}}$ be the number of arrows out of $N$ that land inside the bullseye ($x^2 + y^2 \le 0.25$). Setting the simulated hit rate equal to the new true hit chance:

$$\frac{N_{\text{bullseye}}}{N} \approx \frac{\pi}{16}$$

Multiply both sides by 16 to estimate $\pi$:

$$\hat{\pi}_{\text{bullseye}} = 16 \cdot \frac{N_{\text{bullseye}}}{N} = \frac{16 N_{\text{bullseye}}}{N}$$


## 6. Important notes and observations
- **More arrows give better answers**: When $N$ is small, luck causes the estimated $\pi$ to jump around. As $N$ becomes larger (scaling up through 1k, 10k, 100k, 1000k arrows), random fluctuations balance out and the estimate gets much closer to $\pi \approx 3.14159$.

- **Why the smaller bullseye is less steady**: Cutting the radius in half shrinks the target area to a quarter of its original size thus, reducing the hit chance from $78.54\%$ to $19.64\%$. Because hits happen less often and the small luck difference gets multiplied by 16 instead of 4, the 0.5m estimate jumps around much more unless even more arrows are shot.

- **Using mean and mode across multiple instances**: Running the simulation several times for the same $N$ (such as across 1k, 10k, 100k and 1000k trials) allows us to check the mean and mode rather than relying on the luck of getting a good run or an unlucky one.

- **Limitations**: Random simulation is easy to set up and understand, but it only gives an approximation and usually needs many trials to reach high accuracy.

