# 3과목 합격 판정 / Pass or fail with three subjects
# Pass if the average is 60 or more, but fail if any subject is below 40
a = int(input("첫 번째 과목의 점수를 입력하시오 (Subject 1): "))
b = int(input("두 번째 과목의 점수를 입력하시오 (Subject 2): "))
c = int(input("세 번째 과목의 점수를 입력하시오 (Subject 3): "))

if a < 40 or b < 40 or c < 40:
    print("불합격 (Fail)")
else:
    avg = (a + b + c) / 3
    if avg >= 60:
        print("합격 (Pass)")
    else:
        print("불합격 (Fail)")
