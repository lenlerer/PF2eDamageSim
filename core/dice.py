
import random as rand


#Class for doing basic dice-related tasks
class Dice:
    def __init__(self, num: int, size: int, bonus: int = 0 ):
        #Record relevant attributes for the dice.
        if size <1:
            raise ValueError(f'Dice size must be at least 1. Dice size was {size}')
        self.num = num
        self.size = size
        self.bonus = bonus
    
    def expValue(self) -> float:
        #Return expectation value of the set of dice. This is the average over an infinite number of rolls.
        return self.num * (self.size+1)/2 + self.bonus
    
    def variance(self) -> float:
        #Return the variance of a set of dice.
        #In terms of formulas note that Var(aX + bY) = a^2 * Var(X) + b^2 *Var(Y), where a,b are scalars and X,Y are INDEPENDANT stochastic variables.
        #For dice this results in Var(4dN) = 4 Var(dN) for N sided dice.
        return self.num*(self.size**2 -1)/12

    
    def __str__(self):
        return f"{self.num}d{self.size}+{self.bonus}"
