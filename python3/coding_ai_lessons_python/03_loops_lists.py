# 1단계: 리스트 다루기 (15분)
fruits = ["사과", "바나나", "포도", "딸기"]
print("과일 목록:")
for i, fruit in enumerate(fruits, 1):
    print(f"{i}. {fruit}")

# 2단계: 숫자 맞추기 게임 (20분)
import random
answer = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("1~100 사이 숫자를 맞춰보세요: "))
    attempts += 1
    
    if guess == answer:
        print(f"정답! {attempts}번 만에 맞췄네요!")
        break
    elif guess < answer:
        print("더 큰 수입니다!")
    else:
        print("더 작은 수입니다!")

# 3단계: 미니 프로젝트 - 단어 카운터 (15분)
text = input("문장을 입력하세요: ")
word_count = {}
words = text.split()

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print("단어 빈도:")
for word, count in word_count.items():
    print(f"{word}: {count}번")
