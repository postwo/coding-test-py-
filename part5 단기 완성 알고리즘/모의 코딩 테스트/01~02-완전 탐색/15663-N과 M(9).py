import sys

# n: 배열 원소 개수, m: 뽑을 개수
n, m = map(int, sys.stdin.readline().split(' '))
# nums: 입력 배열, 정렬하여 중복 숫자가 연속되도록
nums = sorted(list(map(int, sys.stdin.readline().split(' '))))
# 예: nums = [1, 1, 2] → 정렬 후 [1, 1, 2]

# 선택한 숫자를 저장할 배열
selected = [0 for _ in range(m)]
# 사용 여부 체크 배열 (nums 배열 인덱스 기준)
used = [0 for _ in range(n)]

def rec_func(k):
    """
    k: 현재 선택할 위치 (0~m-1)
    """
    if k == m:
        # m개 선택 완료 시 출력
        for x in selected:
            sys.stdout.write(str(x) + ' ')
        sys.stdout.write('\n')
    else:
        last_cand = 0  # 이전에 선택한 숫자 저장 (중복 방지)
        for cand in range(n):
            # 이미 선택한 숫자이거나, 이전 숫자와 같으면 스킵
            if used[cand] == 1 or nums[cand] == last_cand:
                continue
            last_cand = nums[cand]

            selected[k] = nums[cand]  # k번째 위치에 선택
            used[cand] = 1            # 사용 표시

            rec_func(k + 1)           # 다음 위치 재귀

            selected[k] = 0           # 선택 취소 (백트래킹)
            used[cand] = 0            # 사용 취소

# 재귀 시작
rec_func(0)
