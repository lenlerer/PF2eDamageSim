from core.dice import Dice
from collections import defaultdict
from typing import Optional
from core.utils import textSanitize
import core.checks as checks
import core.utils as utils

class DamageComponent:
    def __init__(self,damage_type : str,dice : Dice, traits = None):
        #Store sanitized (lowercase + replace whitespace with _) damage type and the dice
        self.damage_type = textSanitize(damage_type)
        self.dice = dice
        self.traits = traits or []

    def __str__(self):
        return self.dice.__str__() + " (" + self.damage_type + ")"



    def expValue(self) -> float:
        #Returns the expectation value of the damage component. This is the average of an infinite number of repeated rolls.
        return self.dice.expValue()
    
    def variance(self) -> float:
        #Returns variance of the damage component.
        return self.dice.variance()
    
    def exp_damage(self,probs : dict) -> float:
        #Similar to expvalue(), but uses a probability table for degrees of success to include enemy AC to determine expected damage.
        
        succ_damage = self.expValue() * probs[checks.degree_of_success.SUCCESS]
            

        if "fatal" in [utils.textSanitize(s) for s in self.traits]:
            new_size = min(12, self.dice.size + 2)
            fatal_dice = Dice(self.dice.num,new_size,self.dice.bonus) #These dice get doubled, the +1 dice from fatal should not be doubled
            fatal_bonus_dice = Dice(1,new_size,0) #This is the non-doubled bonus die from fatal.
            crit_succ_damage = probs[checks.degree_of_success.CRIT_SUCCESS] * (2 * fatal_dice.expValue() + fatal_bonus_dice.expValue())
        else:
            crit_succ_damage = 2*self.expValue() * probs[checks.degree_of_success.CRIT_SUCCESS]
        
        return succ_damage+crit_succ_damage
        



    

class DamagePool:

    def __init__(self, components : Optional[list["DamageComponent"]] = None):
        #Setup components attribute. If components is None, initialize empty list
        self.components = components or []
        
    def add(self, *components : "DamageComponent") -> None:
        #Add a DamageComponent to components
        self.components.extend(components)
    
    def expValue(self) -> float: 
        #returns non-typed expectation value of roll. (Useful for checks).
        result = 0
        for c in self.components:
            result += c.expValue()
        return result
    
    def expValue_by_type(self) -> dict:
        #Return a dict with expectation values for each damage type.
        #Use default dict to avoid having to initialize each damage type.
        result = defaultdict(float)

        for c in self.components:
            result[c.damage_type] += c.expValue()
        return result

    def variance(self) -> float:
        #Return the variance for the full damagepool. We shall ignore resistances for this since they add some VERY pesky edge cases (that do not affect results overmuch)
        result = 0
        for c in self.components:
            result += c.variance()
        return result
    