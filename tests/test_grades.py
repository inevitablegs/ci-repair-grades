from grades import average, letter_grade


def test_average():
    assert average([80, 90, 100]) == 90.0
    assert average([]) == 0.0


def test_letter_grade_boundaries():
    assert [letter_grade(s) for s in (90, 75, 60, 40, 39)] == ["A", "B", "C", "D", "F"]
