N = int(input())
# 입력된 책 제목 수 N
# 예: 입력 "5" → N=5

titles = {}
# 책 제목과 등장 횟수를 저장할 딕셔너리 초기화
# key: 제목, value: 등장 횟수

for i in range(N):
    title = input().strip()
    # 한 줄씩 입력받아 좌우 공백 제거
    # strip() → 공백 제거
    # 예: 입력 "The Hobbit" → title="The Hobbit"

    if title not in titles:
        titles[title] = 1
        # 딕셔너리에 없으면 1로 초기화
        # 예: 'The Hobbit' not in titles → titles['The Hobbit']=1
    else:
        titles[title] += 1
        # 이미 있으면 등장 횟수 1 증가
        # 예: titles['The Hobbit']=1 → titles['The Hobbit']=2

max_title = None
# 등장 횟수가 가장 많은 제목 저장용 변수 초기화

max_cnt = 0
# 최대 등장 횟수 초기화

for title, cnt in titles.items():
    # 딕셔너리의 (key, value) 반복
    # title → 책 제목, cnt → 등장 횟수

    if cnt > max_cnt or (cnt == max_cnt and (max_title is None or title < max_title)):
        # cnt가 최대보다 크면 갱신
        # cnt가 최대와 같으면 사전순으로 작은 제목 갱신
        # max_title is None → 초기 None 상태 처리
        max_title = title
        max_cnt = cnt
        # 최대 등장 횟수와 제목 갱신
        # 예: cnt=3, title='The Hobbit' → max_cnt=3, max_title='The Hobbit'

print(max_title)
# 등장 횟수가 가장 많은 책 제목 출력
# 예: 출력 → 'The Hobbit'
