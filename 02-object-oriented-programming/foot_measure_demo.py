# Andrew Rose
# CSC 231, Section 002

from foot_measure import FootMeasure

# Constructors 
fm = FootMeasure()
fm_feet = FootMeasure(feet = 5)
fm_both = FootMeasure(feet = 5, inches = 5)
fm_inches = FootMeasure(inches = 5)

print(fm)
print(fm_feet)
print(fm_both)
print(fm_inches)

# Addition and Operators
fm1 = FootMeasure(3, 6)
fm2 = FootMeasure(9, 8)
fm3 = FootMeasure(2, 1)
fm4 = FootMeasure(7, 4)

fm_sum = fm1 + fm2
print(fm_sum)
print((fm2 + fm3) < (fm1 + fm4))
print(fm2 >= fm3)
print(fm1 <= fm1)
print(fm2 == fm2)
print(fm4 != fm4)
print(fm4 > fm3)