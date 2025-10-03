import sys

# n: 체스판 크기 (n x n)
n = int(sys.stdin.readline())

# col[r] = c → r행에 퀸이 c열에 놓임
col = [0 for _ in range(n)]
# 예: col = [1, 3, 0, 2] → 4x4 체스판, 각 행에 퀸 위치

# 가능한 경우 수 저장
ans = 0

# 두 퀸이 서로 공격 가능한지 확인
def attackable(r1, c1, r2, c2):
    # 같은 열
    if c1 == c2:
        return True
    # 대각선 (/ 방향)
    if r1 - c1 == r2 - c2:
        return True
    # 대각선 (\ 방향)
    if r1 + c1 == r2 + c2:
        return True
    return False

# row번째 행에 퀸을 놓는 재귀 함수
def rec_func(row):
    global ans
    # 모든 행에 퀸 배치 완료 시
    if row == n:
        ans += 1  # 경우의 수 1 증가
    else:
        # row행에 퀸 놓을 열 후보 탐색
        for cand in range(n):
            possible = True
            # 이전 행의 퀸들과 공격 가능 여부 확인
            for i in range(row):
                if attackable(row, cand, i, col[i]):
                    possible = False
                    break

            # 공격 불가 → 배치 후 다음 행으로 재귀
            if possible:
                col[row] = cand
                rec_func(row + 1)
                col[row] = 0  # 백트래킹: 선택 해제

# 재귀 시작: 0행부터
rec_func(0)

# 모든 경우의 수 출력
print(ans)
