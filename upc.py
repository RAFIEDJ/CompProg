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



print("Enter the first (single) digit: ")
d = int(input())

print("Enter first group of five digits: ")
digits = input().strip()
i1, i2, i3, i4, i5 = map(int, digits)

print("Enter second group of five digits: ")
digits = input().strip()
j1, j2, j3, j4, j5 = map(int, digits)

first_sum = d + i2 + i4 + j1 + j3 + j5
second_sum = i1 + i3 + i5 + j2 + j4
total = (3 * first_sum) + second_sum

print("The check digit is:", (9 - (total - 1) % 10))

