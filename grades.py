"""Student grade calculations for the results portal."""


def average(scores):
    if not scores:
        return 0.0
    return round(sum(scores) / len(scores), 2)


def letter_grade(score):
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 60:
        return "C"
    if score >= 40:
        return "D"
    return "F"
