import datetime

# 현재 날짜와 시간 가져오기
now = datetime.datetime.now()

# 타임 스탬프 어떻게 작성하지?
timestamp = now.timestamp()
print("타임 스탬프:", timestamp)

print("전체 정보:", now)
print("연도만 출력:", now.year)
print("월만 출력", now.month)
