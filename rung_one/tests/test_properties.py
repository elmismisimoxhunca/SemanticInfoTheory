"""Section 9.8 of SPEC.md: the seven properties on 300 random small bodies.

A failure of any of them is a serious finding (SPEC.md, section 9.8)."""
import pytest

import properties


@pytest.fixture(scope="module")
def summary():
    return properties.run()


def test_at_least_300_small_bodies(summary):
    assert summary["bodies"] >= 300
    for index in range(summary["bodies"]):
        body, tokens = properties.random_body(index)
        assert len(tokens) <= 6 and len(body.records) <= 8
        assert all(n in (1, 2) for _, n in body.relations)


def test_the_bodies_are_the_same_on_every_run():
    properties.random_body.cache_clear()
    first = [properties.random_body(i)[0].text() for i in range(20)]
    properties.random_body.cache_clear()
    assert first == [properties.random_body(i)[0].text() for i in range(20)]


@pytest.mark.parametrize("number", sorted(properties.PROPERTIES))
def test_property(summary, number):
    found = summary["properties"][str(number)]
    assert found["checks"] > 0, "the property was never put to the test"
    assert not found["failures"], "\n".join(found["failures"][:5])
