N = int(input())
# 입력된 책 제목 수 N
# 예: 입력 "5" → N=5

titles = []
# 책 제목을 저장할 리스트 초기화

for i in range(N):
    title = input().strip()
    # 한 줄씩 입력받아 좌우 공백 제거
    # strip() → 공백 제거
    # 예: 입력 "The Hobbit" → title="The Hobbit"
    titles.append(title)
    # 리스트에 제목 추가

titles.sort()
# 사전순 정렬
# 예: ['The Hobbit','Harry Potter','The Hobbit','Game of Thrones','The Hobbit'] → 정렬 후 ['Game of Thrones','Harry Potter','The Hobbit','The Hobbit','The Hobbit']

max_title = titles[0]
# 현재 가장 많이 나온 제목 초기값 설정 → 첫 번째 제목
# 예: max_title='Game of Thrones'

max_cnt = 1
# 가장 많이 나온 횟수 초기값 1

cur_cnt = 1
# 현재 연속 카운트 초기값 1

for i in range(1, N):
    if titles[i - 1] != titles[i]:
        cur_cnt = 0
        # 이전 제목과 다르면 현재 연속 카운트 초기화
    cur_cnt += 1
    # 같은 제목이면 연속 카운트 1 증가

    if max_cnt < cur_cnt or (max_cnt == cur_cnt and titles[i] < max_title):
        # 현재 연속 카운트가 최대보다 크거나,
        # 최대와 같지만 사전순으로 더 작은 경우
        max_cnt, max_title = cur_cnt, titles[i]
        # 최대 카운트와 최대 제목 갱신
        # 예: cur_cnt=3, titles[i]='The Hobbit' → max_cnt=3, max_title='The Hobbit'

print(max_title)
# 가장 많이 등장한 제목 출력
# 예: 출력 → 'The Hobbit'
