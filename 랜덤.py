import random

num = random.randint(1,2000)

for i in range(1,13) :
    x = int(input(f"{i}번째: 숫자를 맞춰보세요: "))

    if x < num : print("up")
    elif x > num : print("down")
    else :
        print(f"정답입니다. {i}번째")

if i > 12 :
    print("12회 초과 : 다시 시도하세요: 값{num} 임")
