# 운전면허 / Driver's license test
# Class 1 passes at 70+, class 2 passes at 60+ (assumed criteria)
kind = int(input("1종 or 2종을 입력하시오 (Enter class 1 or 2): "))

if kind == 1:
    score = int(input("점수를 입력하시오 (Enter score): "))
    if score >= 70:
        print("합격 (Pass)")
    else:
        print("불합격 (Fail)")
elif kind == 2:
    score = int(input("점수를 입력하시오 (Enter score): "))
    if score >= 60:
        print("합격 (Pass)")
    else:
        print("불합격 (Fail)")
else:
    print("1이나 2종에서만 입력하시오 (Please enter 1 or 2 only)")
