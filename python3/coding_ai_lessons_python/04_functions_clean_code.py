# 1단계: 기본 함수 만들기 (20분)
def greet(name, age):
    return f"안녕하세요! {name}님, {age}살이시군요!"

def calculate_area(radius):
    return 3.14159 * radius ** 2

print(greet("김철수", 16))
print(f"반지름 5인 원의 넓이: {calculate_area(5):.2f}")

# 2단계: 미니 프로젝트 - 암호 생성기 (30분)
import random
import string

def generate_password(length=8, include_symbols=True):
    characters = string.ascii_letters + string.digits
    if include_symbols:
        characters += "!@#$%^&*"
    
    password = ""
    for _ in range(length):
        password += random.choice(characters)
    return password

def check_password_strength(password):
    score = 0
    if len(password) >= 8: score += 1
    if any(c.isupper() for c in password): score += 1
    if any(c.islower() for c in password): score += 1
    if any(c.isdigit() for c in password): score += 1
    if any(c in "!@#$%^&*" for c in password): score += 1
    
    if score >= 4:
        return "강함"
    elif score >= 2:
        return "보통"
    else:
        return "약함"

# 사용 예시
while True:
    length = int(input("암호 길이 (6-20): "))
    if 6 <= length <= 20:
        break
    print("6-20 사이로 입력해주세요.")

password = generate_password(length)
strength = check_password_strength(password)
print(f"생성된 암호: {password}")
print(f"강도: {strength}")
