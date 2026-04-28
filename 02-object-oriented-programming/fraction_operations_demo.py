# Andrew Rose
# CSC 231, 002

from fraction_number import Fraction


fract1 = Fraction(1, 2)
fract2 = Fraction(5, 6)
fract3 = Fraction(0,1)
fract4 = Fraction(345, 3750)

print(fract1, fract2)

fract3.setNumerator(7)
fract3.setDenominator(35)
print(f"Set Numerator and Denominator: {fract3}")

print(f"Reduced: {fract4.reduce()}")

#Operators: +, -, *, /

total = fract1 + fract2 
print(f"Sum: {total}")
difference = fract3 - fract1
print(f"Difference: {difference}")
print(f"Multiplication: {fract3 * fract1}")
print(f"True Division: {fract2 / fract4}")

#Operators: ==, !=, <, >, =<, =>

print(f"Equal:", fract2 == fract4)
print(f"Not Equal: ", fract2 != fract3)
print(f"Less Than:", fract1 < fract4)
print(f"Greater Than:", fract2 > fract1)
print(f"Less Than or Equal:", fract4 <= fract1)
print(f"Greater Than or Equal:", fract1 >= fract1)



