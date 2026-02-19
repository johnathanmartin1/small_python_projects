# -*- coding: utf-8 -*-
"""
Created on Fri Dec  5 23:50:03 2025

@author: John
"""
import numpy as np

def function(x):
    return x+x**2

def integral(func, a, b, h):
    integral = 0
    for value in np.linspace(a,b,h):
        integral += func(value)*(b-a)/h
    return integral

print(integral(function,0,5,1000))
print(integral(function,0,5,2000))
print(integral(function,0,5,4000))
print(integral(function,0,5,8000))
print(integral(function,0,5,16000))
print(integral(function,0,5,32000))
print(integral(function,0,5,64000))
print(integral(function,0,5,128000))

class OrderBook:
    def __init__(self, asset : str) -> None:
        self.asset : str = asset
        self.price : float
        self.sell_price : float
      
    def set_prices(self, prices, sell) -> None:
        self.price = prices
        self.sell_price = sell
            
    def __str__(self) -> str:
        return f"{self.asset}, price = {self.price}, sell price = {self.sell_price}"
        
                  
book = OrderBook("micro")
book.set_prices(3.43, 2.43)

print(book)