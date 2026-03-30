import core.classes as cls
import pytest

@pytest.mark.parametrize("level,expected", [
    (1,4),
    (5,4),
    (10,5),
    (11,5),
    (20,6)
])
def test_key_ability(level :int, expected : int) -> None:
    assert cls.playerClass().key_ability(level) == expected

def test_playerClass_proficiency_raises_error() -> None:
    with pytest.raises(NotImplementedError):
        cls.playerClass().proficiency(2)

def test_playerClass_weapon_spec_raises_error() -> None:
    with pytest.raises(NotImplementedError):
        cls.playerClass().weapon_spec(3)

@pytest.mark.parametrize("level,expectedPotency", [
    (16,3),
    (17,3),
    (11,2),
    (10,2),
    (3,1),
    (2,1),
    (1,0),
])
def test_potency_progression(level,expectedPotency) -> None:
    assert cls.playerClass().potency(level) == expectedPotency

@pytest.mark.parametrize("level,expectedStriking",[
    (20,4),
    (19,4),
    (11,3),
    (12,3),
    (3,2),
    (4,2),
    (2,1),
    (1,1),
])
def test_striking_progression(level,expectedStriking):
    assert cls.playerClass().striking(level) == expectedStriking