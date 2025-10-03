import sys
sys.setrecursionlimit(10**6)  # 재귀 깊이 증가: n, m이 커도 안전하게 DFS/재귀 수행 가능

# 재귀 + 메모이제이션 함수
# i: 단계, last: 현재 값
# mem[i][last]: 이미 계산된 i, last 값 저장
def solve(i, last):
    if last <= 0:          # last가 0 이하이면 더 이상 계산할 필요 없음
        return 0
    if i == 1:             # i가 1이면 last 값 그대로 반환 (기본 조건)
        return last
    if mem[i][last] == -1: # 아직 계산하지 않은 경우
        # 규칙: solve(i-1, last//2) + solve(i, last-1)
        mem[i][last] = solve(i - 1, last // 2) + solve(i, last - 1)
    return mem[i][last]     # 계산된 값 반환

# 입력: t = 테스트 케이스 개수
# 예시 입력: "2" → t=2
t = int(sys.stdin.readline())

for _ in range(t):
    # 각 테스트 케이스 입력: n, m
    # 예시 입력: "2 4" → n=2, m=4
    n, m = map(int, sys.stdin.readline().split())

    # 메모이제이션 테이블 초기화 (-1 = 미계산)
    mem = [[-1] * (m + 1) for _ in range(n + 1)]

    # 재귀 함수 호출 및 결과 출력
    print(solve(n, m))
