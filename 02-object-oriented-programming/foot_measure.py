# Andrew Rose
# CSC 231, Section 002

class FootMeasure:
    def __init__(self, feet = 0, inches = 0):
        if inches >= 12:
            feet += inches // 12
            inches = inches % 12

        self.feet = feet
        self.inches = inches
    
    def __str__(self):
        return (f"{self.feet} ft. {self.inches} ins.")
    
    def __add__(self, other):
        add_feet = self.feet + other.feet
        add_inches = self.inches + other.inches
        return(FootMeasure(add_feet, add_inches))
    
    def __eq__(self, other): # ==
        if self.feet == other.feet and self.inches == other.inches:
            return True
        else:
            return False
        
    def __ne__(self, other): # !=
        if self.feet != other.feet or self.inches != other.inches:
            return True
        else:
            return False
        
    def __lt__(self, other): # <
        if (self.feet * 12) + self.inches < (other.feet * 12) + other.inches:
            return True
        else:
            return False

    def __gt__(self, other): # >
        if (self.feet * 12) + self.inches > (other.feet * 12) + other.inches:
            return True
        else:
            return False

    def __le__(self, other): # <=
        if (self.feet * 12) + self.inches <= (other.feet * 12) + other.inches:
            return True 
        else:
            return False

    def __ge__(self, other): # >=
        if (self.feet * 12) + self.inches >= (other.feet * 12) + other.inches:
            return True
        else:
            return False

