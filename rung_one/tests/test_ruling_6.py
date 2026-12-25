"""The decided cases of ruling 6 (section 9 of SPEC.md), from part_a.py."""
import pytest

from helpers import case_params, check_case


@pytest.mark.parametrize("case", case_params(ruling=6))
def test_case(case):
    check_case(case)
