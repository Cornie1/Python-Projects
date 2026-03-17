"""input_Number= int(input("Input a Number"))
if input_Number%2==0:
    print("number is even")
else:
    print("number is odd")

"""
import re
input_year= input("Input a Number")
if len(input_year) > 4:
    print("not a year")
#validation rule to see if its actually a recent year past 999
elif len(input_year)<4:
    print("not a year")
#validation rule to see if its actually a recent year past 999
else:    
    if (input_year%4==0 and input_year%100 != 0) or input_year%400:
        print("this is a leap year")

