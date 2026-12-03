# Turbocharged calculator
#
# Run with `python3 -i calc.py`

from math import *

def f_to_c(fahrenheit):
    return (5/9)*(fahrenheit-32)

def c_to_f(celsius):
    return ((9/5)*celsius)+32

def c_to_k(celsius):
    return celsius+273.15

def k_to_c(kelvin):
    return kelvin-273.15

def psi_to_bar(psi):
    return psi*0.0689476

print("TURBOCALC 1.0")
