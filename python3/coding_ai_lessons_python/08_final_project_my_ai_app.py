# 영화/음악 추천 AI
def movie_recommender():
    # 사용자 취향 데이터 입력
    genres = ["액션", "로맨스", "코미디", "SF", "호러"]
    user_ratings = {}
    
    print("각 장르를 10점 만점으로 평가해주세요:")
    for genre in genres:
        rating = int(input(f"{genre}: "))
        user_ratings[genre] = rating
    
    # 영화 데이터베이스 (간단화)
    movies = {
        "어벤져스": {"액션": 10, "SF": 8, "코미디": 6},
        "타이타닉": {"로맨스": 10, "액션": 3},
        "기생충": {"코미디": 7, "액션": 5}
    }
    
    # 추천 점수 계산
    recommendations = {}
    for movie, movie_genres in movies.items():
        score = 0
        for genre, rating in movie_genres.items():
            if genre in user_ratings:
                score += rating * user_ratings[genre] / 10
        recommendations[movie] = score
    
    # 결과 출력
    sorted_movies = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
    print("\n=== 추천 영화 ===")
    for movie, score in sorted_movies:
        print(f"{movie}: {score:.1f}점")

movie_recommender()

import random

class ChatBot:
    def __init__(self, name):
        self.name = name
        self.responses = {
            "안녕": ["안녕하세요!", "반가워요!", "좋은 하루예요!"],
            "날씨": ["오늘 날씨 좋네요!", "비가 올 것 같아요", "햇살이 따뜻해요"],
            "공부": ["열심히 공부하고 계시는군요!", "화이팅!", "쉬엄쉬엄 하세요"],
            "안녕히": ["안녕히 가세요!", "또 만나요!", "좋은 하루 되세요!"]
        }
        self.mood = 5  # 1-10 점수
    
    def respond(self, message):
        message = message.lower()
        for keyword, responses in self.responses.items():
            if keyword in message:
                response = random.choice(responses)
                self.mood += 1 if self.mood < 10 else 0
                return f"{self.name}: {response} (기분: {self.mood}/10)"
        
        return f"{self.name}: 잘 모르겠어요. 다른 말씀해주세요!"

# 챗봇 사용
bot = ChatBot("AI친구")
print(f"{bot.name}가 준비되었습니다!")

while True:
    user_input = input("당신: ")
    if user_input == "종료":
        break
    print(bot.respond(user_input))
