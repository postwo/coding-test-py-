import sys

# n: 1~n까지 숫자, m: 뽑는 개수
n, m = map(int, sys.stdin.readline().split(' '))
# 예: n=4, m=2 → 1~4 중 2개 뽑는 조합

# 선택된 숫자를 저장할 배열
selected = [0 for _ in range(m)]
# 예: m=2 → selected = [0,0]

# 재귀 함수 정의: k번째 위치에 숫자 선택
def rec_func(k):
    """
    k: 현재 선택할 위치 (0~m-1)
    """
    if k == m:
        # m개를 다 선택했으면 출력
        for x in selected:
            sys.stdout.write(str(x) + ' ')
        sys.stdout.write('\n')
    else:
        # start: 선택 후보의 시작값
        # 첫 번째 위치이면 1부터, 그 외에는 직전 선택 값 + 1부터
        start = 1 if k == 0 else selected[k - 1] + 1

        # start~n까지 후보 탐색
        for cand in range(start, n + 1):
            # 선택
            selected[k] = cand
            # 다음 위치 선택 재귀
            rec_func(k + 1)
            # 선택 취소 (선택 배열 초기화)
            selected[k] = 0

# 재귀 시작: 첫 번째 위치
rec_func(0)
