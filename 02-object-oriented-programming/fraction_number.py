# Andrew Rose
# CSC 231, Section 002

class Fraction:
    def __init__(self, numerator = 0, denominator = 1):
        self.numerator = numerator
        self.setDenominator(denominator)

    def __str__(self):
        return(f"{self.numerator}/{self.denominator}")

    def getNumerator(self):
        return(self.numerator)
        
    def getDenominator(self):
        return(self.denominator)
    
    def setNumerator(self, new_numerator):
        self.numerator = new_numerator
        
    def setDenominator(self, new_denominator):
        if new_denominator <= 0:
            raise ValueError
        self.denominator = new_denominator
        
    def reduce(self):
        reduced = self.__calcGCD(self.numerator, self.denominator)
        self.numerator //= reduced
        self.denominator //= reduced
        return(self)
        
    def __calcGCD(self, numerator, denominator):
        m = abs(numerator)
        n = denominator

        if m == 0:
            return(n)
        
        while m % n != 0:
            oldm = m
            oldn = n
            m = oldn
            n = oldm % oldn
        return(n)
    
    def __add__(self, other): #a/b + c/d = (ad + bc)/bd
        added_numerator = (self.numerator * other.denominator) + (other.numerator * self.denominator)
        added_denominator = self.denominator * other.denominator
        return(Fraction(added_numerator, added_denominator).reduce())
    
    def __sub__(self, other): #a/b - c/d = (ad-bc)/bd
        sub_numerator = (self.numerator * other.denominator) - (other.numerator * self.denominator)
        sub_denominator = self.denominator * other.denominator
        return(Fraction(sub_numerator, sub_denominator).reduce())
    
    def __mul__(self, other): #Multiply Across
        mul_numerator = self.numerator * other.numerator
        mul_denominator = self.denominator * other.denominator
        return(Fraction(mul_numerator, mul_denominator).reduce())
    
    def __truediv__(self, other): #Keep, Change, Flip
        if other.numerator == 0:
            raise ZeroDivisionError("Can't divide by zero.")
        true_numerator = self.numerator * other.denominator 
        true_denominator = self.denominator * other.numerator
        if true_denominator < 0:
            true_numerator *= -1
            true_denominator *= -1
        return(Fraction(true_numerator, true_denominator).reduce())
    
    def __eq__(self, other):
        if self.numerator * other.denominator == self.denominator * other.numerator:
            return True
        else:
            return False
        
    def __ne__(self, other):
       if self.numerator * other.denominator != self.denominator * other.numerator:
           return True
       else:
           return False
       
    def __neg__(self):
        return(Fraction(-self.numerator, self.denominator))
       
    def __lt__(self, other): # ad < cb
        if (self.numerator * other.denominator) < (self.denominator * other.numerator):
            return True
        else:
            return False
        
    def __gt__(self, other):
        if (self.numerator * other.denominator) > (self.denominator * other.numerator):
            return True
        else:
            return False
        
    def __le__(self, other):
        if (self.numerator * other.denominator) <= (self.denominator * other.numerator):
            return True
        else: 
            return False
    
    def __ge__(self, other):
        if (self.numerator * other.denominator) >= (self.denominator * other.numerator):
            return True
        else:
            return False

