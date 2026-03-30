import core.creatures as creatures
import core.classes as cls
from dataclasses import dataclass
import core.damage as dmg
import core.strikes as strikes


@dataclass
class SimContext:
    """Obect containing much of the context needed for a calculation of expected damage for an Action.execute()
    
    Attributes:
        player_class: the class of the character.
        level: player level
        creature_difficulty: AC and DC modifier for calculating a creature's defences
    """
    player_class: cls.playerClass
    level : int
    creature_difficulty : creatures.Difficulty = creatures.Difficulty.MODERATE


class WeaponStrikeAction():
    def execute(self, context : SimContext, weaponDiceSize : int,traits : list[str]) -> float:
        """Determine the expected damage of a strike action.
        
        Args:
            context: dataclass containing variables needed to execute the strike
            weaponDiceSize: the size of the damage dicec for the weapon used to strike
        
        """

        #Compute bonus to-hit
        bonus_to_hit = context.player_class.key_ability + context.player_class.potency + context.player_class.proficiency
        
        #Compute the flat damage bonus
        flat_dmg_bonus = context.player_class.weapon_spec + context.player_class.key_ability

        #Construct damage pool for the strike
        #This is not my favorite behaviour, but here we forcibly rescale the number of weapon damage dice.
        #In practice this is fine since all weapons have a base damage of a single die.

        for component in context.base_damage_pool.components:
            #rescale damage pool here



        #Construct a strike

        