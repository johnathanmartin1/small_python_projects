# -*- coding: utf-8 -*-
"""
Created on Fri May  7 18:00:29 2021
Fibonachi methods
@author: John
"""
'''Function using recursion'''
from functools import lru_cache

@lru_cache(1000)#without cache the program takes an expenential amount of time
def fib(n):
    if n == 1:
        return 1
    if n == 2:
        return 1
    if n>2:
        fibber = fib(n-1) + fib(n-2)
        return fibber
    
for n in range(1,101):
    print(n,':',fib(n))

'''Using a list method to evaluate fib sequence'''    
y=[1,1]
for n in range(2,100) :
    y.append(y[n-1]+y[n-2])
print(y)