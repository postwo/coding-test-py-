import sys

# 재귀 함수: 현재 row 행에 퀸을 배치하는 모든 경우의 수 계산
# n = 체스판 크기, row = 현재 행, col_used = 열 사용 체크
# diag1_used = 좌상→우하 대각선 사용 체크, diag2_used = 우상→좌하 대각선 사용 체크
def solve(n, row, col_used, diag1_used, diag2_used):
    # 모든 행에 퀸 배치 완료하면 경우 1 반환
    if row == n:
        return 1

    count = 0  # 현재 row에서 가능한 경우의 수
    for col in range(n):
        # 현재 열과 대각선이 사용되지 않았으면 퀸 배치 가능
        if not col_used[col] and not diag1_used[row + col] and not diag2_used[row - col + n - 1]:
            col_used[col] = True          # 열 사용 체크
            diag1_used[row + col] = True  # 좌상→우하 대각선 체크
            diag2_used[row - col + n - 1] = True  # 우상→좌하 대각선 체크

            # 다음 행으로 재귀 호출
            count += solve(n, row + 1, col_used, diag1_used, diag2_used)

            # 백트래킹: 사용 표시 되돌리기
            col_used[col] = False
            diag1_used[row + col] = False
            diag2_used[row - col + n - 1] = False

    return count  # 현재 row에서 가능한 모든 경우 합산 반환

# 입력: 체스판 크기 N
# 예시 입력: 8
n = int(sys.stdin.readline())

# 열 사용 여부 초기화 (False = 사용 가능)
col_used = [False] * n

# 대각선 사용 여부 초기화 (총 2n-1개 대각선)
diag1_used = [False] * (2 * n - 1)
diag2_used = [False] * (2 * n - 1)

# N-Queens 가능한 경우의 수 출력
# 예시 출력: 92 (8x8 체스판 기준)
print(solve(n, 0, col_used, diag1_used, diag2_used))
