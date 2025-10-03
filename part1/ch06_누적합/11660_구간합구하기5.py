import sys
input = sys.stdin.readline
# sys.stdin.readline 사용 → 빠른 입력 처리
# 주의: 입력 문자열 끝에 '\n'이 포함되므로 필요 시 strip() 사용 가능

N, M = map(int, input().split())
# N: 2차원 배열 크기(N x N), M: 구간 합 쿼리 수
# 예: 입력 "4 3" → N=4, M=3

acc = [[0] * (N + 1)] + [[0] + list(map(int, input().split())) for _ in range(N)]
# 2차원 배열 입력 받기
# acc[i][j] → (i,j) 위치 값 저장, 1-based index 사용
# 앞 행과 열 0 추가 → 경계 처리 편리
# 예: 입력
# 1 2 3 4
# 2 3 4 5
# 3 4 5 6
# 4 5 6 7
# acc 초기:
# [
#  [0,0,0,0,0],
#  [0,1,2,3,4],
#  [0,2,3,4,5],
#  [0,3,4,5,6],
#  [0,4,5,6,7]
# ]

for x in range(1, N + 1):
    for y in range(1, N + 1):
        acc[x][y] += acc[x][y - 1] + acc[x - 1][y] - acc[x - 1][y - 1]
        # 2차원 누적합 계산
        # 현재 위치까지 합 = 왼쪽 + 위쪽 + 현재 값 - 겹치는 대각선
        # 예: acc[1][1] = 1 + 0 + 0 - 0 = 1
        # acc[2][2] = 3 + 3 + 3 - 1 = 8 (1+2+2+3 = 8)

for _ in range(M):
    x1, y1, x2, y2 = map(int, input().split())
    # 쿼리 입력: 구간 (x1,y1) ~ (x2,y2)
    # 예: "2 2 3 3" → x1=2, y1=2, x2=3, y2=3
    print(acc[x2][y2] - acc[x1 - 1][y2] - acc[x2][y1 - 1] + acc[x1 - 1][y1 - 1])
    # 구간 합 계산:
    # 구간 합 = 오른쪽 아래 - 왼쪽 위 제외 - 왼쪽 제외 - 위 제외 + 겹친 부분 다시 더함
    # 예: 구간 [2,2]~[3,3] → acc[3][3]-acc[1][3]-acc[3][1]+acc[1][1]
    # 2차원 누적합 활용 시 O(1) 계산 가능
