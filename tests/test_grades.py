from grades import average, class_topper, letter_grade, pass_rate

STUDENTS = {"Asha": [92, 88, 95], "Ravi": [40, 40, 40], "Meera": [35, 20, 41]}


def test_average():
    assert average([80, 90, 100]) == 90.0
    assert average([]) == 0.0


def test_letter_grade_boundaries():
    assert [letter_grade(s) for s in (90, 75, 60, 40, 39)] == ["A", "B", "C", "D", "F"]


def test_class_topper():
    assert class_topper(STUDENTS) == "Asha"


def test_pass_rate():
    assert pass_rate(STUDENTS) == 66.7
