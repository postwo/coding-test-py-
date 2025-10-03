# N: 줄 수, B: 허용되는 최대 검은색(B) 수, W: 최소 확보해야 하는 흰색(W) 수
N, B, W = map(int, input().split())
# 예: N=8, B=2, W=3

# 색상 문자열 입력
color = input()
# 예: "WBWWBBWB"

# 슬라이딩 윈도우용 변수 초기화
white_count = 0  # 현재 윈도우 내 흰색 개수
black_count = 0  # 현재 윈도우 내 검은색 개수
ans = 0          # 최댓값 저장
next_index = 0   # 윈도우 오른쪽 끝 인덱스

# i: 윈도우 시작 인덱스
for i in range(N):
    # next_index를 오른쪽으로 이동하며 조건 충족 구간 확장
    while next_index < N:
        # 조건: 현재 검은색 수가 B를 초과하면 멈춤
        if black_count == B and color[next_index] == 'B':
            break
        # 색상에 따라 카운트 증가
        if color[next_index] == 'W':
            white_count += 1
        else:
            black_count += 1
        # 윈도우 오른쪽 확장
        next_index += 1

    # 조건 충족: 흰색 >= W이면 최대 길이 갱신
    if white_count >= W:
        ans = max(ans, next_index - i)
        # 예: i=0, next_index=5 → ans = max(0,5-0)=5

    # 시작 인덱스 이동: i번째 색상 제거
    if color[i] == 'W':
        white_count -= 1
    else:
        black_count -= 1

# 최종 결과 출력: 조건 충족 최대 구간 길이
print(ans)
