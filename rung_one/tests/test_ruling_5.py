"""The decided cases of ruling 5 (section 9 of SPEC.md), from part_a.py."""
import pytest

from helpers import case_params, check_case


@pytest.mark.parametrize("case", case_params(ruling=5))
def test_case(case):
    check_case(case)
