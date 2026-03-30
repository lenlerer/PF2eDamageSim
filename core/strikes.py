import core.damage as dmg
import core.checks as checks




class Strike:
    def __init__(self, bonus : int, target_AC: int, damage_pool : dmg.DamagePool):
        #Intialize the basic stuff.
        self.bonus = bonus
        self.ac = target_AC
        self.damage = damage_pool

        #Comptue probability DoS table:
        self.probs = checks.check(self.bonus,self.ac).probs

    def expected_damage(self) -> float:
        #Cleanest way to include things like fatal and deadly is to compute damage on a component basis.
        expected_damage = 0
        for component in self.damage.components:
            expected_damage += component.exp_damage()
        return expected_damage
