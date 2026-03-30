#Here we just want to test the Dice class:
import pytest
from core.dice import Dice

#Does initialization work and correctly set attributes correctly??
def test_init_valid():
    d = Dice(2,6,1)
    assert d.num == 2
    assert d.size == 6
    assert d.bonus == 1 


#Do we succesfully raise a ValueError if we have an invalid dice size?
#Use pytest for this
@pytest.mark.parametrize("size", [0,-1,-10])
def test_invalid_dice_size(size):
    with pytest.raises(ValueError):
        Dice(1,size)

@pytest.mark.parametrize("num,size,bonus,expected", [
    (1,6,0,3.5), #1d6
    (1,8,0,4.5), #1d8
    (2,10,0,11), # 2d10
    (1,4,2,4.5), # 1d4+2
])
def test_exp_value(num,size,bonus,expected):
    d = Dice(num,size,bonus)
    assert d.expValue() == pytest.approx(expected)

@pytest.mark.parametrize("num,size,bonus,var",[
    (1,6,0,(6**2 - 1)/12), #1d6
    (1,8,0,(8**2 - 1)/12), #1d8
    (2,10,0,2*(10**2 - 1)/12), # 2d10
    (1,4,2,(4**2 - 1)/ 12), # 1d4+2
])
def test_var(num,size,bonus,var):
    d = Dice(num,size,bonus)
    assert d.variance() == pytest.approx(var)

testD = Dice(1,2,0)