from hypothesis import given, strategies as st


@given(st.lists(st.integers(min_value=1, max_value=4), max_size=20))
def test_total_sks_never_exceeds_limit(courses):
    selected = []
    total = 0
    for sks in courses:
        if total + sks > 24:
            break
        selected.append(sks)
        total += sks

    assert sum(selected) <= 24
