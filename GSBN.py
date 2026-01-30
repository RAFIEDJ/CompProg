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


print("Enter ISBN: ")
pref, grou, publ, item, chec = map(int, input().split('-'))
print("GS1 prefix: ", pref) 
print("Group identifier: ", grou) 
print("Publisher code: ", publ) 
print("Item number: ", item) 
print("Check digit: ", chec)
