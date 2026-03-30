
#DO NOT INSTANTIATE PLAYERCLASS ON ITS OWN. IT'S THE FRAMEWORK FOR SPECIFIC CLASSES LIKE FIGHTER, ROGYE ETC.
class playerClass:

    def key_ability(self,level : int) -> int:
        """Determine key ability bonus at a given level. Assumes key ability is maximized at every level
        
        Args:
            level: level of the character
        
        Returns:
            key ability bonus for a character at a given level
        """

        if level >= 20:
            return 6
        if level >= 10: #no need for elif, since return terminates the function
            return 5
        return 4
    
    #Proficiencies and weapon specializations are linked to specific classes. So should be defined there
    def proficiency(self, level: int) -> int:
        """Proficiency bonus at a given level. Must be implemented by subclass."""
        raise NotImplementedError
    
    def weapon_spec(self, level : int) -> int:
        """Weapon specialization at a given level. Must be implemented by subclass."""
        raise NotImplementedError
    
    #Automatic Bonus Progression is assumed
    def potency(self, level: int) -> int:
        """Potency runes, for +x to hit. Based on ABP.
        
        Args:
            level: level of the character

        Returns:
            Potency rune bonus to attack at a given level.
        """
        if level >= 16:
            return 3
        if level >= 10:
            return 2
        if level >= 2:
            return 1
        return 0

    def striking(self, level: int) -> int:
        """Function to determine the number of weapon dice at a given level. Based on ABP
        
        Args:
            level: level of the character
        
        Returns:
            Number of damage dice for a weapon.
        """
        if level >= 19:
            return 4
        if level >= 11:
            return 3
        if level >= 3:
            return 2
        return 1

class fighter(playerClass):
        
    def proficiency(self, level):
        """Subclass implementation of proficiency. Return the proficiency bonus for strikes at a given level.
        Assumes your proficiency with a given weapon is maximal at each level, i.e. no advanced weapons.
        
        Args:
            level: level of the player character
        
        Returns:
            proficiency bonus at the given level
        """
        if level >=13:
            return 8+level
        if level >=5:
            return 6+level
        return 4+level
    
    def weapon_spec(self, level):
        """Returns the weapon specialization bonus at a given level. Assumes your proficiency with the weapon is maximal at each level, i.e. no advanced weapons.
        
        Args:
            level: level of the player character.

        Returns:
            weapon specialization damage bonus at a given level.
        """
        if level >= 15:
            return 8
        if level >=13:
            return 4
        if level >= 7:
            return 3