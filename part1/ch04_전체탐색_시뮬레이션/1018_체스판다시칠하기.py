N, M = map(int, input().split())
# N: 행의 개수, M: 열의 개수 입력받음
# 예: "10 13" → N=10, M=13

map = [input() for _ in range(N)]
# 보드 상태 입력받음 (문자열 N개)
# 각 문자열은 'B'(검은 칸), 'W'(하얀 칸)로 이루어짐
# 예: ["BBBBBBBBWBWBW",
#      "BBBBBBBBBWBWB",
#      "BBBBBBBBWBWBW",
#      ...]


def count_diff(row, col, pattern):
    cnt = 0
    for i in range(row, row + 8):          # 8행 검사
        for j in range(col, col + 8):      # 8열 검사
            # pattern: "BW" 또는 "WB"
            # (i + j) % 2 == 0 → 시작 색
            # (i + j) % 2 == 1 → 반대 색
            if map[i][j] != pattern[(i + j) % 2]:
                cnt += 1
    return cnt


ans = N * M
# 최댓값으로 초기화 (모든 칸 다 바꾼다고 가정)

for i in range(N - 7):       # 가능한 시작 행 (N-7개)
    for j in range(M - 7):   # 가능한 시작 열 (M-7개)
        cnt_BW = count_diff(i, j, "BW")   # 왼쪽 위가 B인 경우
        cnt_WB = count_diff(i, j, "WB")   # 왼쪽 위가 W인 경우
        ans = min(ans, min(cnt_BW, cnt_WB))
        # 두 패턴 중 더 적게 칠하는 경우 선택


print(ans)
# 전체 보드에서 8x8을 선택했을 때
# 다시 칠해야 하는 최소 칸 수 출력