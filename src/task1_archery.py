import random
import math


def shoot_arrows(N):
  hits = 0

  #Smaller Bulleye hits
  bullseye_hits = 0

  for i in range(N): #Simulating shooting arrow
    #This generates the random coordinates
    x = random.uniform(-1,1)
    y = random.uniform(-1,1)

    #Confirms if the arrows have successfully hit the target
    if x**2 + y**2 <= 1:
      hits += 1

    #Checks if the arrow hits the smaller bullseye when r = 0.5m
    if x**2 + y**2 <= 0.25:
      bullseye_hits += 1

  return hits, bullseye_hits


if __name__ == "__main__":
  N = 100000 #Numbers of arrows used

  hits, bullseye_hits = shoot_arrows(N)
  misses = N - hits
  bullseye_misses = N - bullseye_hits

  #Probability calculation section
  probability = hits / N

  #Estimation of "π"
  estimated_pi = 4 * probability

  #Displaying of Results
  print("Target Results with Radius 1m")
  print("Total Number of Arrows:",N)
  print("Hits Made:",hits)
  print("Misses Made:",misses)
  print("Estimated Hit Probability:",probability)
  print("Theoretical Hit Probability:",math.pi / 4)
  print("Estimated Pi:",estimated_pi)
  print("Actual Pi:",math.pi)

  #Smaller Bullseye Probability Calculation
  bullseye_probability = bullseye_hits / N

  #Estimation of Pi
  bullseye_estimated_pi = 16 * bullseye_probability

  #Displaying Smaller Bullseye Results
  print("\nTarget Results with Radius 0.5m")
  print("Bullseye Hits Made:", bullseye_hits)
  print("Bullseye Misses Made:", bullseye_misses)
  print("Estimated Hit Probability:", bullseye_probability)
  print("Theoretical Hit Probability:", math.pi / 16)
  print("Estimated Pi:", bullseye_estimated_pi)
  print("Actual Pi:", math.pi)
