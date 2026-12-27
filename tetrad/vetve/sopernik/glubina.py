"""Branch "an opponent with the same method", the rule of depth (decision 86, TASK 37).

What share of opponents stays within the first n steps of reasoning if the steps
follow a Poisson distribution with parameter tau (the model of Camerer, Ho, Chong 2004, pp. 863, 867).
The values of tau are from Table II of the same paper (pp. 874-876): 1.0 chief executives;
1.5 the authors' general suggestion; 2.8 portfolio managers; 3.0 Caltech students;
3.7 game theorists. The calculation is ours; laboratory values of tau have not been checked on real opponents.
"""
import math

def share_up_to(tau, n):
    return sum(math.exp(-tau) * tau ** k / math.factorial(k) for k in range(n + 1))

for tau in (1.0, 1.5, 2.8, 3.0, 3.7):
    print(f"tau={tau}: up to step 2 {share_up_to(tau, 2):.3f}, up to step 5 {share_up_to(tau, 5):.3f}")
