import sys

# DFS 함수: row, col = 현재 위치
def solve(row, col):
    result = 0
    # 상, 우, 하, 좌 이동
    for i in range(4):
        nr, nc = row + dr[i], col + dc[i]
        # 범위를 벗어나면 넘어감
        if is_out_of_bound(nr, nc, r, c):
            continue

        next_char = board[nr][nc]  # 다음 위치의 알파벳 인덱스
        route = 1 << next_char      # 비트마스크로 알파벳 표시

        # 이미 같은 경로로 방문했으면 패스
        if visited[nr][nc] == (visited[row][col] | route):
            continue

        # 이미 사용한 알파벳이면 패스
        if check[next_char]:
            continue

        # 방문 처리
        visited[nr][nc] = visited[row][col] | route
        check[next_char] = True

        # 재귀 호출 후 최대값 갱신
        result = max(result, solve(nr, nc))

        # 백트래킹
        check[next_char] = False

    return result + 1  # 현재 위치 포함

# 범위 체크 함수
def is_out_of_bound(row, col, bound_r, bound_c):
    return row < 0 or row >= bound_r or col < 0 or col >= bound_c

# 입력: r=행, c=열
# 예시 입력:
# 2 4
r, c = map(int, sys.stdin.readline().split())

# 보드 입력
# 예시 입력:
# CAAB
# ADCB
board = []
for _ in range(r):
    line = sys.stdin.readline().strip()
    # 알파벳을 0~25 인덱스로 변환
    board.append([ord(ch) - ord('A') for ch in line])

# 상, 우, 하, 좌 이동 델타
dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]

# 각 칸 방문 상태 기록(비트마스크)
visited = [[0] * c for _ in range(r)]

# 알파벳 사용 여부 체크 배열
check = [False] * 26

# 시작점 방문 처리
check[board[0][0]] = True
visited[0][0] = 1 << (board[0][0])

# DFS 호출 후 결과 출력
print(solve(0, 0))
