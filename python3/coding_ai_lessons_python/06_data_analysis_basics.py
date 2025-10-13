# 데이터 분석 라이브러리 소개 및 실습
import pandas as pd
import matplotlib.pyplot as plt

# 1단계: 학생 성적 데이터 분석 (25분)
# CSV 데이터 생성
data = {
    '이름': ['김철수', '이영희', '박민수', '최지은', '정다훈'],
    '수학': [85, 92, 78, 96, 88],
    '영어': [90, 85, 82, 94, 91],
    '과학': [88, 89, 85, 92, 87]
}

df = pd.DataFrame(data)
print("=== 성적 데이터 ===")
print(df)
print(f"\n수학 평균: {df['수학'].mean():.1f}")
print(f"영어 평균: {df['영어'].mean():.1f}")
print(f"과학 평균: {df['과학'].mean():.1f}")

# 총점 계산 및 순위
df['총점'] = df['수학'] + df['영어'] + df['과학']
df['순위'] = df['총점'].rank(ascending=False)
print("\n=== 최종 결과 ===")
print(df.sort_values('순위'))

# 2단계: 간단한 시각화 (25분)
plt.figure(figsize=(10, 6))

# 과목별 평균 점수 그래프
subjects = ['수학', '영어', '과학']
averages = [df[subject].mean() for subject in subjects]

plt.subplot(1, 2, 1)
plt.bar(subjects, averages, color=['red', 'blue', 'green'])
plt.title('과목별 평균 점수')
plt.ylabel('점수')

# 학생별 총점 그래프
plt.subplot(1, 2, 2)
plt.bar(df['이름'], df['총점'], color='purple')
plt.title('학생별 총점')
plt.xticks(rotation=45)
plt.ylabel('총점')

plt.tight_layout()
plt.show()
