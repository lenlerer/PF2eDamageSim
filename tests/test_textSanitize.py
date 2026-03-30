from core.utils import textSanitize
import pytest


@pytest.mark.parametrize("input,output",[
    ("hello","hello"),
    ("hEllO", "hello"),
    ("hEy YoU", "hey_you"),
])
def test_text_sanitation(input,output):
    #We want to ensure sanitation works.
    assert textSanitize(input) == output