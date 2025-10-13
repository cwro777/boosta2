# 1단계: 성적 판별기 (20분)
score = int(input("점수를 입력하세요: "))
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "D"
print(f"당신의 학점은 {grade}입니다")

# 2단계: 미니 프로젝트 - 심리테스트 프로그램 (30분)
print("=== 성격 테스트 ===")
q1 = input("새로운 사람들과 만나는 것을 좋아하나요? (y/n): ")
q2 = input("계획을 세우는 것을 좋아하나요? (y/n): ")
q3 = input("혼자 있는 시간을 즐기나요? (y/n): ")

score = 0
if q1 == 'y': score += 1
if q2 == 'y': score += 1
if q3 == 'n': score += 1

if score >= 2:
    print("당신은 외향적인 성격입니다! 🎉")
else:
    print("당신은 내향적인 성격입니다! 📚")
