N, M, T = map(int, input().split())
# N: 행 개수, M: 열 개수, T: 세대 수
# 예: 입력 "4 5 3" → N=4, M=5, T=3

K, A, B = map(int, input().split())
# K: 생존/탄생 확인 범위 반경
# A, B: 생존/탄생 최소·최대 기준
# 예: 입력 "1 2 3" → K=1, A=2, B=3

board = [[0] * (M + 1)] + [[0] + list(input().rstrip()) for _ in range(N)]
# 보드 입력, 1-based index 편의를 위해 0-padding
# 예: 입력
# ".*..*"
# "**..."
# "....."
# "*.*.*"
# board = [
#   [0,0,0,0,0,0],
#   [0,'.','*','.','.','*'],
#   [0,'*','*','.','.','.'],
#   [0,'.','.','.','.','.'],
#   [0,'*','.','*','.','*']
# ]

acc = [[0] * (M + 1) for _ in range(N + 1)]
# 2차원 누적합 배열 초기화
# acc[i][j] = (1,1)부터 (i,j)까지 '*' 개수 누적

def set_prefix_sum(N, M):
    # 2D prefix sum 설정 함수
    for i in range(1, N + 1):
        for j in range(1, M + 1):
            # 누적합 = 위 + 왼쪽 - 대각선 위쪽 + 현재 위치
            acc[i][j] = acc[i - 1][j] + acc[i][j - 1] - acc[i - 1][j - 1]
            if board[i][j] == '*':
                acc[i][j] += 1
            # 예: board[2][2]='*', acc[2][2]=acc[1][2]+acc[2][1]-acc[1][1]+1

def get_range_sum(N, M, K, row, col, alive):
    # (row,col) 중심, 반경 K 구간 '*' 개수 계산
    # alive: 현재 칸 '*' 여부(1=alive,0=dead) 제외
    left, right = max(0, col - K - 1), min(M, col + K)
    # col 범위: 1-based 기준으로 좌우 경계
    up, down = max(0, row - K - 1), min(N, row + K)
    # row 범위: 1-based 기준으로 상하 경계
    # 2D 누적합 활용 → O(1) 구간 합
    return acc[down][right] - acc[down][left] - acc[up][right] + acc[up][left] - alive
    # alive 빼줌 → 중심 칸 제외
    # 예: alive=1이면, 중심 '*' 하나 제외한 주변 '*' 개수 반환

for _ in range(T):
    set_prefix_sum(N, M)
    # 매 세대마다 누적합 초기화
    for i in range(1, N + 1):
        for j in range(1, M + 1):
            if board[i][j] == '*':
                # 살아있는 칸 → 주변 '*' 개수 확인
                near_alive = get_range_sum(N, M, K, i, j, 1)
                if near_alive < A or B < near_alive:
                    # 생존 조건 불만족 → 죽음
                    board[i][j] = '.'
            else:
                # 빈 칸 → 주변 '*' 개수 확인
                near_alive = get_range_sum(N, M, K, i, j, 0)
                if A < near_alive and near_alive <= B:
                    # 탄생 조건 만족 → 새로운 '*' 생성
                    board[i][j] = '*'

# 최종 보드 출력
print(*[''.join(board[i][1:]) for i in range(1, N + 1)], sep='\n')
# 예: 최종 출력
# .*..*
# **..*
# ..*..
# *..**
