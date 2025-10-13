# 1단계: 출력과 변수 (15분)
print("안녕하세요! 저는 AI 개발자가 될 거예요!")
name = "김철수"
age = 16
print(f"제 이름은 {name}이고, 나이는 {age}살입니다.")

# 2단계: 계산기 만들기 (20분)
num1 = int(input("첫 번째 숫자: "))
num2 = int(input("두 번째 숫자: "))
print(f"덧셈: {num1 + num2}")
print(f"곱셈: {num1 * num2}")

# 3단계: 미니 프로젝트 - BMI 계산기 (15분)
height = float(input("키(cm): ")) / 100
weight = float(input("몸무게(kg): "))
bmi = weight / (height ** 2)
print(f"당신의 BMI는 {bmi:.1f}입니다")
