def check_quality(score):
    if score >= 90:
        return "Pass"
    else:
        return "Fail"

print(check_quality(90))