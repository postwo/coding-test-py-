import sys

# n: 1~n까지 숫자, m: 뽑는 개수
n, m = map(int, sys.stdin.readline().split(' '))
# 예: n=3, m=2 → 1,2,3 중 2개를 뽑는 순열

# 선택된 숫자를 저장할 배열
selected = [0 for _ in range(m)]
# 예: m=2 → selected = [0,0]

# 사용 여부 체크 배열 (1~n 인덱스 사용)
used = [0 for _ in range(n + 1)]
# 예: used = [0,0,0,0]

# 재귀 함수 정의: k번째 위치에 숫자 선택
def rec_func(k):
    """
    k: 현재 선택할 위치
    """
    if k == m:
        # m개를 다 선택했으면 출력
        for x in selected:
            sys.stdout.write(str(x) + ' ')
        sys.stdout.write('\n')
    else:
        # 1~n까지 후보 탐색
        for cand in range(1, n + 1):
            if used[cand]:
                # 이미 선택된 숫자면 건너뜀
                continue
            # 선택
            selected[k] = cand
            used[cand] = 1
            # 다음 위치 선택 재귀
            rec_func(k + 1)
            # 선택 취소 (백트래킹)
            selected[k] = 0
            used[cand] = 0

# 재귀 시작: 첫 번째 위치
rec_func(0)
