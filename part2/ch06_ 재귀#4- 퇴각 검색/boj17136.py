# 1~5 크기 색종이 개수 초기화 (index=0은 사용 안함)
# 예시: [0, 5, 5, 5, 5, 5] → 1~5 크기 색종이 각각 5장
paper = [0, 5, 5, 5, 5, 5]

# 10x10 보드 초기화, 1=붙여야 하는 부분, 0=빈 공간
board = [[0] * 11 for _ in range(11)]

# 최소 사용 색종이 수 초기값
result = 26  # 최대 25장 사용 가능, 초기값은 그보다 크게

# 다음 1이 있는 위치 찾기
def find_next(row, col):
    for r in range(row, 10):
        for c in range(10):
            if board[r][c] == 1:
                return r, c
    return -1, -1  # 더 이상 1이 없으면 종료

# size 크기의 색종이를 row,col 위치에 놓을 수 있는지 확인
def is_valid(row, col, size):
    if row + size > 10 or col + size > 10:
        return False
    for r in range(size):
        for c in range(size):
            if board[row + r][col + c] == 0:  # 1이 아닌 칸이 있으면 불가
                return False
    return True

# 색종이 붙이기/제거
def fill(row, col, size, color):
    for r in range(size):
        for c in range(size):
            board[row + r][col + c] = color

# DFS 백트래킹
def solve(row, col, cnt):
    global result
    # 현재 cnt가 이미 최소값 이상이면 더 탐색할 필요 없음
    if result <= cnt:
        return
    r, c = find_next(row, col)  # 다음 1 위치 찾기
    if r == -1 and c == -1:     # 모든 1을 덮었으면
        result = cnt             # 최소값 갱신
        return

    # 1~5 크기 색종이를 순회
    for size in range(1, 6):
        if paper[size] == 0:  # 남은 색종이 없으면 스킵
            continue
        if not is_valid(r, c, size):  # 놓을 수 없으면 스킵
            continue
        # 색종이 사용
        paper[size] -= 1
        fill(r, c, size, 0)       # 1→0으로 덮기
        solve(r, c, cnt + 1)      # 재귀 탐색
        fill(r, c, size, 1)       # 백트래킹: 원상 복구
        paper[size] += 1           # 색종이 복구

# 입력: 10x10 보드
# 예시 입력:
# 1 0 0 0 0 0 0 0 0 0
# 1 1 1 1 1 0 0 0 0 0
# ...
for i in range(10):
    row = list(map(int, input().split()))
    for j in range(10):
        board[i][j] = row[j]

# DFS 시작
solve(0, 0, 0)

# 결과 출력
if result == 26:  # 덮을 수 없으면 -1
    print(-1)
else:
    print(result)
