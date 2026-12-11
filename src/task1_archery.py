import random
import math 

N = 100000 #Numbers of arrows used

hits = 0
misses = 0

for i in range(N): #Simulating shooting arrow
  #This generates the random coordinates for the simulation
  x = random.uniform(-1,1)
  y = random.uniform(-1,1)

  #Confirms if the arrows have successfully hit the target
  if x**2 + y**2 <= 1:
    hits += 1
  else:
    misses += 1

#Probability calculation section
probability = hits / N

#Estimation of "π"
estimated_pi = 4 * probability

#Displaying the Results in a Structured Manner
print("Total Number of Arrows:",N)
print("Hits Made:",hits)
print("Misses Made:",misses)
print("Estimated Hit Probability:",probability)
print("Theoretical Hit Probability:",math.pi / 4)
print("Estimated Pi:",estimated_pi)
print("Actual Pi:",math.pi)

  
  

