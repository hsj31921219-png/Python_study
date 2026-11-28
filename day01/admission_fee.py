# 입장료 / Admission fee
# 0~6: 무료(free), 7~17: 10,000원, 18~64: 20,000원, 65+: 무료(free)
age = int(input("나이를 입력하시오 (Enter your age): "))

if age >= 18:
    if age >= 65:
        print("무료 (Free)")
    else:
        print("20,000원")
elif age >= 7:
    print("10,000원")
else:
    print("무료 (Free)")
