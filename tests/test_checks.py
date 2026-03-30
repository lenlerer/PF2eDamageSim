import pytest
from core.checks import check, degree_of_success

#Things we need to test:
#Nat 1/20 behavior
#'Regular' behavior
#Are bonuses correctly added?
def test_nat_one():
    p = check(0,10)
    assert p.probs[degree_of_success.CRIT_FAIL] == 1/20
def test_nat_twenty():
    p = check(0,20)
    assert p.probs[degree_of_success.CRIT_SUCCESS] == 1/20
def test_bonuses():
    #+1 bonus should be the same as reducing DC by 1. If this is correct, bonuses should be working correctly.
    pBase = check(0,10)
    pPlusOne = check(1,11)
    assert pBase.probs == pPlusOne.probs