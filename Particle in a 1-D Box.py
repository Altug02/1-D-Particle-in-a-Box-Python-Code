#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Feb 21 14:46:06 2026

@author: altugaydemir
"""
from math import *
import matplotlib.pyplot as plt

# Principal Quantum Number
n = int(input('Enter the energy level: '))

# Box Lenght
L = int(input('Enter the box lenght: '))
different_L_Values = []
probability_L = []
x = 0.00000
# The List That Contains the Results
results = []
prob_results = []

# Normalized Wavefunction
def psi(n,L,x):
    psi = sqrt(2/L)*sin((n*pi*x)/L)
    return psi

#Probability 
def prob(n,L,x):
    prob = psi(n,L,x)*psi(n,L,x)
    return prob

# Evaluation of the Wavefunction at Different x Values   
while x <= L:
    x += 0.000001
    different_L_Values.append(x)
    results.append(psi(n,L,x))
    prob_results.append(prob(n,L,x))

# Graphing the Results for Wavefunction
plt.plot(different_L_Values, results)
plt.title('Wavefunction')
plt.xlabel('Box Lenght')
plt.ylabel('$\psi$')
plt.show()

# Graphing the Results for Probability
plt.plot(different_L_Values, prob_results)
plt.title(r"$|\psi|^2$ Distribution")
plt.xlabel('Box Lenght')
plt.ylabel('$|\psi|^2$')
plt.show()