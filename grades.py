"""Student grade calculations for the results portal."""

# (minimum score, letter), highest first
GRADE_BOUNDARIES = [(90, "A"), (75, "B"), (60, "C"), (40, "D")]


def average(scores):
    if not scores:
        return 0.0
    return round(sum(scores) / len(scores), 2)


def letter_grade(score):
    for boundary, letter in GRADE_BOUNDARIES:
        if score > boundary:
            return letter
    return "F"


def class_topper(students):
    """students maps a name to that student's list of scores."""
    return max(students, key=lambda name: average(students[name]))


def pass_rate(students, pass_mark=40):
    passed = [name for name, scores in students.items() if average(scores) >= pass_mark]
    return round(100 * len(passed) / len(students), 1)
