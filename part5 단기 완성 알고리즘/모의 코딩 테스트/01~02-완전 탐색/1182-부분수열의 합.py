import sys

# n: 배열의 원소 개수, S: 목표 합
n, S = map(int, sys.stdin.readline().split(' '))
# 예: 입력 n=3, S=3

# nums: 원소 배열
nums = list(map(int, sys.stdin.readline().split(' ')))
# 예: 입력 nums = [1, 2, 1]

# 정답 카운트 초기화
ans = 0

# 재귀 함수 정의
def rec_func(k, value):
    """
    k: 현재 탐색 중인 인덱스
    value: 지금까지 선택한 원소들의 합
    """
    if k == n:
        # 배열 끝에 도달했을 때
        global ans
        if value == S:
            # 현재 합이 목표 S와 같으면 카운트 증가
            ans += 1
            # 예: value=3 → ans +=1

    else:
        # 1. 현재 원소를 선택하는 경우
        rec_func(k + 1, value + nums[k])
        # 예: k=0, value=0 → rec_func(1, 1)

        # 2. 현재 원소를 선택하지 않는 경우
        rec_func(k + 1, value)
        # 예: k=0, value=0 → rec_func(1, 0)

# 재귀 함수 실행
rec_func(0, 0)
# 처음: k=0, value=0 → 선택/미선택으로 모든 부분집합 탐색

# S=0인 경우, 공집합도 세므로 1개 빼줌
if S == 0:
    ans -= 1

# 최종 정답 출력
print(ans)
# 예: nums=[1,2,1], S=3 → 부분집합 합=3인 경우
# 부분집합: [1,2], [2,1] → ans=2
