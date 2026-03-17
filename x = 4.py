x = 4
x = "Aaron"
print(x)

x=str(3)
y=int(3)
z=float(3)
print(x,y,z)
#Rules for python variables:
"""Start with a letter or underscore character
no Start Number
Only Alpha numeric characters
MyVariableName or my_variable_name or myVariablename any way all same"""

x, y, z= "Orange","Banana","cherry"
print(x,y,z)

#same value to Multi Variable
x=y=z="Orange"
print(x,y,z)
#Unpacking a collection of values into Variables
EFT = ["Guns","BS","Desync"]
x,y,z = EFT
print(x,y,z)

#Global Variables, Can be used by everone both inside of functions and outside

x="Desync"

def myfunc():
    print("EFT is "+x)

myfunc()

#global Keyword variable in function variable is local and can only be used in that function
#to create global variable inside a function you can use global keywords
def myfunc():
    global x
    x="Cheeto"

myfunc()

print("Eft has alot of "+x)

#Strings
#can also be assigned to a variable like a normal value 
print("Wow")
print('Bam')

Bruh= "Bruh"
print(Bruh)

#multiline strings
a = """BRUH MOMENT I DONT KNOW HWAT TO PUT HERE, THIS IS
    SAMPLE TEXT WTF AM I SUPPOSED TO PUT HERE,
     I AINT TYPING WHATS ON THE BOARD"""
print(a)

#Strings are arrays of bytes represent unicode characters
#Python has no character data type, a single charater is simple a string with a length of 1
#[] can be used to access elements of the string
tark="Desync, Bullshit"
print(tark[1])

#looping through strings
for x in"Tark":
    print(x)

b="Stupid, Tark"
print(len(b))

#check string
txt = "the best things in life are free!"
print("free" in txt)

#if statements
txt ="The best things in life are free!"
if "free" in txt:
    print("Yes, 'free' is present")

    txt =("The best things in life are free!")
    print("expensive" not in txt)

#slicing returning a range of characters by using slicing syntax
#specify start of index and end of index represented by a colon to return a part of the a string
b="hello, World!"
print(b[2:5])

#simple printing in upper or lower
a = "hello, world!"
print(a.upper())

a = "hello, world!"
print(a.lower())

#removing whitespace. space before and or after the actual ext using Strip()
a = " Hello, world!"
print(a.strip()) # returns "Hello, World!"

#replace string The replace() metho replaces a string with another string
a="EFT SUCKS"
print(a.replace("E","J"))

#split String split string into sub strings if it finds and insace of a separator
a="Eft, Sucks, Bruh"
print(a.split(",")) #returns [Eft, sucks, bruh]

#string Concatenation. Basically a combonation of two strings ect
A="Bruh"
B="BRUHHHHH"
c=A+" "+B
print(c)

#escape characters to insert illegal characters into a string, will just give you an error code

#three numeric types int float complex float as in CSGO, int as in INTERGER, Complex as in Complex Characters.
x = 1 #int
y = 2.3 #Float
z = 1 #complex
