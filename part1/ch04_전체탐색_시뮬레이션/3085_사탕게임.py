N = int(input())
# 보드의 크기 N 입력 (NxN)
# 예: 입력 "5" → N=5

board = [list(input()) + [0] for _ in range(N)]
# 각 행을 리스트로 변환 후 끝에 0 추가 (범위 체크 용)
# 예: 입력 "CCPPC" → list("CCPPC")+[0] → ['C','C','P','P','C',0]

board.append([0] * (N + 1))
# 마지막에 한 행 추가 (범위 체크용)
# 예: N=5 → [0,0,0,0,0,0] 추가

res = 1
# 최대 연속 캔디 수 저장, 초기값 1 (최소 한 개)

def calc_col_score(col):
    global res
    # 특정 열(col)에서 최대 연속 색상 수 계산 후 res 업데이트

    if col >= N:
        return
        # 열이 범위를 벗어나면 종료

    max_score = 1
    tmp = 1
    color = board[0][col]
    # 첫 번째 행의 색상 기준

    for i in range(1, N):
        if board[i][col] != color:
            max_score = max(max_score, tmp)
            tmp = 1
            color = board[i][col]
            # 색상이 바뀌면 연속 길이 비교 후 초기화
        else:
            tmp += 1
            # 같은 색이면 연속 길이 증가

    res = max(res, max(max_score, tmp))
    # 열에서 최대 연속 길이를 전체 결과(res)와 비교 후 업데이트
    # 예: col=[C,C,P,P,C] → 최대 연속 2 → res=max(res,2)

def calc_row_score(row):
    global res
    # 특정 행(row)에서 최대 연속 색상 수 계산 후 res 업데이트

    if row >= N:
        return
        # 행이 범위를 벗어나면 종료

    max_score = 1
    tmp = 1
    color = board[row][0]
    # 첫 번째 열의 색상 기준

    for i in range(1, N):
        if board[row][i] != color:
            max_score = max(max_score, tmp)
            tmp = 1
            color = board[row][i]
            # 색상이 바뀌면 연속 길이 비교 후 초기화
        else:
            tmp += 1
            # 같은 색이면 연속 길이 증가

    res = max(res, max(max_score, tmp))
    # 행에서 최대 연속 길이를 전체 결과(res)와 비교 후 업데이트
    # 예: row=['C','C','P','P','C'] → 최대 연속 2 → res=max(res,2)

def swap_candy(row, col):
    color = board[row][col]
    # 현재 위치의 색상 저장

    if color != board[row + 1][col]:
        board[row][col], board[row + 1][col] = board[row + 1][col], board[row][col]
        # 아래쪽 캔디와 교환
        calc_row_score(row)
        calc_row_score(row + 1)
        calc_col_score(col)
        # 교환 후 영향을 받는 행과 열 점수 계산
        board[row][col], board[row + 1][col] = board[row + 1][col], board[row][col]
        # 원래 상태로 복원

    if color != board[row][col + 1]:
        board[row][col], board[row][col + 1] = board[row][col + 1], board[row][col]
        # 오른쪽 캔디와 교환
        calc_col_score(col)
        calc_col_score(col + 1)
        calc_row_score(row)
        # 교환 후 영향을 받는 행과 열 점수 계산
        board[row][col], board[row][col + 1] = board[row][col + 1], board[row][col]
        # 원래 상태로 복원

# 초기 상태에서 각 행과 열의 최대 연속 길이 계산
for i in range(N):
    calc_row_score(i)
    calc_col_score(i)

# 각 위치에서 가능한 교환 시도
for i in range(N):
    for j in range(N):
        swap_candy(i, j)

print(res)
# 최종 최대 연속 캔디 길이 출력
# 예: 입력 보드
# C C P P C
# C P P P C
# P P C C P
# C P C P C
# P C P C P
# 출력: 최대 연속 길이 res=3
