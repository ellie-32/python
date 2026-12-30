user_1 = input("user_1 (가위 바위 보 중 하나를 내시오) : ")
user_2 = input("user_2 (가위 바위 보 중 하나를 내시오) : ")
 
rock = '바위'
scissors = '가위'
paper = '보'


if user_1 == rock and user_2 ==scissors or user_1 == scissors and user_2 == paper or user_1 == paper and user_2 == rock :
    print("user_1님이 승리하셨습니다")

elif user_1 == scissors and user_2 ==rock or user_1 == paper and user_2 == scissors or user_1 == rock and user_2 == paper :
    print("user_2님이 승리하셨습니다")

else :
    print("무승부입니다")























