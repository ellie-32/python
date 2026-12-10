##num1 = int(input("첫 번째 숫자 입력 : "))
##num2 = int(input("두 번째 숫자 입력 : "))
##
##print(f"num1 // num2 = {num1 // num2}")
##print(f"num1 % num2 = {num1 % num2}")
##print(f"num1 ** num2 = {num1 ** num2}")

##num1 = int(input("숫자를 입력해주세요 : "))
##
##print(f"{num1 // 4}")
##print(f"{num1 % 4}")
##print(f"{num1 ** 4}")

##kg = input("몸무게(kg)을/를입력하세요 : ")
##m = input("키(m)를 입력하세요 : ")
##
##num = int(kg)
##num1 =float(m)
##num2 =num1**2
##num3 = num / num2
##print(f"BMI 지수는 {num3:.2f}")

##sec = int(input("초 입력 : "))
##
##min = sec // 60
##sec = sec % 60
##
##hour = min // 60
##min = min % 60
##
##day = hour // 24
##hour = hour % 24
##
##print(f"{day}일 {hour}시간{min}분{sec}초")

##number = int(input("세 자리 숫자 입력 : "))
##
##number1 = number % 10
##number = number // 10
##
##number10 = number % 10
##number100 = number // 10
##
##print(f"백의 자리 : {number100}")
##print(f"십의 자리 : {number10}")
##print(f"일의 자리 : {number1}")

##won = input("물건의 가격을 입력합니다 :")#550
##
##won1 = int(won)
##식 = 1000 - won1
##print(식)#450
##
##won500 = 식 // 500
##식 %= 500
##
##won100 = 식 // 100
##식 %= 100
##
##won50 = 식 // 50
##식 %= 50
##
##won10 = 식 // 10
##
##print(f"500원 {won500} 개")
##print(f"100원 {won100} 개")
##print(f"50원 {won50} 개")
##print(f"10원 {won10} 개")

##number = int(input("다섯 자리 숫자를 입력합니다 : "))
##
##number1 = number % 10
##number = number // 10
##
##number10 = number % 10
##number = number // 10
##
##number100 = number % 10
##number = number // 10
##
##number1000 = number % 10
##
##number10000 = number // 10
##
##print(f"만의 자리 : {number10000}")
##print(f"천의 자리 : {number1000}")
##print(f"백의 자리 : {number100}")
##print(f"십의 자리 : {number10}")
##print(f"일의 자리 : {number1}")

##num1 = int(input("첫 번째 숫자 입력 : "))
##num2 = int(input("두 번째 숫자 입력 : "))
##num3 = int(input("세 번째 숫자 입력 : "))
##
##print(f"10000 += num1 -> {10000 + num1}")
##print(f"10000 -= num2 -> {10000 - num2}")
##print(f"10000 *= num3 -> {10000 * num3}")

##txt = input("문자열 입력 : ")
##num = input("숫자 입력 : ")
##
##txt2 = txt
##txt += num
##txt2 *= int(num)
##
##print(txt)
##print(txt2)

##n1, n2, n3 = input("숫자 3개를 입력해주세요 : ").split(" ")
##
##num = 100
##
##n_1 = int(n1)
##num -= n_1
##
##n_2 = int(n2)
##num -= n_2
##
##n_3 = int(n3)
##num -= n_3
##
##print(num)

##num = input("숫자 입력 : ")
##txt = input("문자열 입력 : ") 
##
##
##txt *= int(num)
##
##print(txt)

##
##egg = int(input("계란 개수 입력 : "))
##tmp = egg
##tmp %= 30
##egg //= 30
##print("계란 {0}판, 나머지 {1}개".format(egg,tmp))

##first = int(input("피자를 몇 등분할까? : "))
##second = int(input("한 조각을 몇 등분할까? : "))
##pizza = 100
##pizza /= first
##pizza /= second
##
##print(f"이 조각은 피자 한 판의 {pizza:.2f}%")

##num1 = input("4자리 숫자를 입력해주세요 : ")
##
##num_ori = int(num1)
##
##num = num_ori
##
##num %= 10
##
##print(num)
##
##num_ori //= 10
##num = num_ori
##
##num %= 10
##
##print(num)
##
##
##num_ori //= 10
##num = num_ori
##
##num %= 10
##
##print(num)
##
##
##num_ori //= 10
##num = num_ori
##
##print(num)

##f1, f2, f3, f4, f5 = input("숫자 5개를 입력해주세요 : ").split(' ')
##
##f1 = float(f1)
##f2 = float(f2)
##f3 = float(f3)
##f4 = float(f4)
##f5 = float(f5)
##
##f12345 = (f1 + f2 + f3 + f4 + f5)/5
##
##print(f"{f12345:.3f}")

##str1, str2 = input("문자열을 입력해주세요 : ").split(' ')
##
##new1 = str1[0]
##new2 = str2[0]
##
##new_1 = new1.upper()
##new_2 = new2.upper()
##
##new1_1 = str1[1:]
##new2_2 = str2[1:]
##
##new_1 += new1_1
##new_2 += new2_2
##
##print(new_1,new_2)







##num1 = float(input("첫 번째 숫자 입력 : "))
##num2 = float(input("두 번째 숫자 입력 : "))
##
##print(f"num1 > num2 = {num1 > num2}")
##print(f"num1 < num2 = {num1 < num2}")
##
##print(f"num1 >= num2 = {num1 >= num2}")
##print(f"num1 <= num2 = {num1 <= num2}")
##
##print(f"num1 == num2 = {num1 == num2}")
##print(f"num1 != num2 = {num1 != num2}")
##
##num1 = float(input("첫 번째 숫자 입력 : "))
##num2 = float(input("두 번째 숫자 입력 : "))
##num3 = float(input("세 번째 숫자 입력 : "))
##
##ascending = num1 < num2 < num3
##descending = num1 > num2 > num3
##
##print(type(ascending), type(descending))
##print(f"num1<num2<num3 = {ascending}")
##print(f"num1>num2>num3 = {descending}")


##num1 = int(input("숫자를 입력해주세요 : "))
##
##print(f"{num1 < 100}")
##
##
##num2 = int(input("숫자를 입력해주세요 : "))
##
##print(f"{30 < num2 <60}")



num1 = float(input("첫 번째 숫자 입력 : "))
num2 = float(input("두 번째 숫자 입력 : "))

print(f"둘 다 양수? = {num1 > 0 and num2 > 0}")
print(f"하나라도 양수? = {num1 > 0 or num2 > 0}")

print(f"num1은 0인가? = {not num1}")
print(f"num2는 0인가? = {not num2}")





























