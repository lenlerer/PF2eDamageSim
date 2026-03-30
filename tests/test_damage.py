import core.dice as dice
import core.damage as dmg
import core.strikes as strikes
import core.checks as checks
import pytest

def test_expected_damage_no_traits():
    #Check that base calculations are working as expected
    d = dice.Dice(1, 10)  # d10
    component = dmg.DamageComponent("fire", d)
    pool = dmg.DamagePool([component])

    strike = strikes.Strike(0, 10, pool)

    probs = strike.probs
    expected = (
        5.5 * probs[checks.degree_of_success.SUCCESS]
        + 2 * 5.5 * probs[checks.degree_of_success.CRIT_SUCCESS]
    )

    assert component.exp_damage(probs) == pytest.approx(expected)

def test_expected_damage_fatal():
    #Check that fatal damage is calculated as correct. Dice size increase as well as +1 dice.
    d = dice.Dice(1, 10)  # d10
    component = dmg.DamageComponent("fire", d,traits = ['fatal'])
    pool = dmg.DamagePool([component])

    strike = strikes.Strike(0, 10, pool)

    probs = strike.probs
    expected = (
        5.5 * probs[checks.degree_of_success.SUCCESS]
        + (2 * 6.5 + 6.5) * probs[checks.degree_of_success.CRIT_SUCCESS]
    )

    assert component.exp_damage(probs) == pytest.approx(expected)

def test_expected_damage_cap():
    #Ensure that dice size does not go beyond a d12 on fatal.
    d = dice.Dice(2, 12)  # 2d12
    component = dmg.DamageComponent("fire", d, traits = ['fatal'])
    pool = dmg.DamagePool([component])

    strike = strikes.Strike(0, 10, pool)

    probs = strike.probs
    expected = (
        2*6.5 * probs[checks.degree_of_success.SUCCESS]
        + (2 * 2*6.5 + 6.5) * probs[checks.degree_of_success.CRIT_SUCCESS]
    )

    assert component.exp_damage(probs) == pytest.approx(expected)