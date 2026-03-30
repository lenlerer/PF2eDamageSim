from enum import Enum



AC_BY_LEVEL = {
    1: 15, 2: 17, 3: 18, 4: 20, 5: 21,
    6: 23, 7: 24, 8: 26, 9: 27, 10: 29,
    11: 30, 12: 32, 13: 33, 14: 35, 15: 36,
    16: 38, 17: 39, 18: 41, 19: 42, 20: 44
}

class Difficulty(Enum):
    LOW = -2
    HIGH = 1
    EXTREME = 4
    MODERATE = 0

def get_ac_by_level(level : int, difficulty: Difficulty = Difficulty.MODERATE) -> int:
    """Returns the AC of a creature at a given level
    
    Args:
        level: the creature level to refer to. Assume player level = creature level.
        difficulty: determines the modifier to use when calcualting AC. Refer to the Difficulty class to see modifiers.

    Returns:
        AC of the creature, modified by difficulty
    """
    return AC_BY_LEVEL[level] + difficulty.value
