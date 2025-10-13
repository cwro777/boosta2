# 1단계: 키로 몸무게 예측하는 AI (30분)
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# 샘플 데이터 (키, 몸무게)
height_data = np.array([150, 160, 165, 170, 175, 180, 185]).reshape(-1, 1)
weight_data = np.array([45, 55, 60, 65, 70, 75, 80])

# AI 모델 훈련
model = LinearRegression()
model.fit(height_data, weight_data)

# 예측해보기
my_height = float(input("당신의 키(cm)를 입력하세요: "))
predicted_weight = model.predict([[my_height]])[0]
print(f"예측 몸무게: {predicted_weight:.1f}kg")

# 그래프로 확인
plt.scatter(height_data, weight_data, color='blue', label='실제 데이터')
plt.plot(height_data, model.predict(height_data), color='red', label='AI 예측선')
plt.scatter([my_height], [predicted_weight], color='green', s=100, label='내 예측값')
plt.xlabel('키 (cm)')
plt.ylabel('몸무게 (kg)')
plt.legend()
plt.title('키-몸무게 예측 AI')
plt.show()

# 2단계: 미니 프로젝트 - 시험 점수 예측 (20분)
# 공부시간으로 시험점수 예측하는 모델
study_hours = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)
test_scores = np.array([50, 55, 65, 70, 80, 85, 90, 95])

score_model = LinearRegression()
score_model.fit(study_hours, test_scores)

study_time = float(input("공부시간(시간)을 입력하세요: "))
predicted_score = score_model.predict([[study_time]])[0]
print(f"예상 시험점수: {predicted_score:.1f}점")
