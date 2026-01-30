#*********************************************************
#* From C PROGRAMMING: A MODERN APPROACH, Second Edition *
#* By K. N. King Copyright 2000-2010, 1996 W.W. Norton & *
#* Company. All rights reserved.                         *
#* This code may not be copied or distributed in any *
#* form without permission.                             *
#*********************************************************

# dweight.c (Chapter 16, page 392)
# Determines whether a person is underweight, normal weight,
# overweight, or obese based on weight and height.


FREEZING_POINT = 32.0
SCALE_FACTOR = (5.0/9.0)

print("Enter Fahrenheit temperature: ")
fahrenheit = float(input())
celsius = (fahrenheit - FREEZING_POINT) * SCALE_FACTOR
print("Celsius equivalent: ", celsius)

