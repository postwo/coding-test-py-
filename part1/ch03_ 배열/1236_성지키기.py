# 입력: 성의 크기 N(행), M(열)
N, M = map(int, input().split())

# 성을 표현할 2차원 배열(리스트) 초기화
castle = [[0] * M for _ in range(N)]
# 예: N=3, M=4 → [[0,0,0,0], [0,0,0,0], [0,0,0,0]]

row = 0  # 모든 열을 검사했을 때 필요한 경비원 수
col = 0  # 모든 행을 검사했을 때 필요한 경비원 수

# 성의 구조 입력받기 (N줄)
for i in range(N):
    line = input()       # 한 줄 문자열 입력 (예: "..X.")
    flag = False         # 해당 행에서 'X'가 있었는지 여부
    for j in range(M):
        castle[i][j] = line[j]  # castle[i][j] 에 문자 저장
        if line[j] == 'X':      # 경비원이 있는 칸이면
            flag = True
    if flag == False:   # 한 행에 'X'가 전혀 없으면
        col += 1        # 경비원이 반드시 필요하므로 카운트 증가

# 열 단위로 검사
for i in range(M):
    # [castle[j][i] for j in range(N)] → 열 기준으로 원소 모으기
    # 예: 첫 번째 열 → [castle[0][0], castle[1][0], ..., castle[N-1][0]]
    if 'X' not in [castle[j][i] for j in range(N)]:
        row += 1   # 그 열에 경비원이 전혀 없으면 카운트 증가

# 필요한 경비원 수는 행과 열 중 더 큰 값
print(max(row, col))